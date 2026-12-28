#!/usr/bin/env python3
"""拾阅裁剪批次 2：移除 RSS 页面层。

保留（避免连锁爆炸 + 不动数据库）：
  - MainRouteRssSort / MainRouteRssRead：纯路由键，MainActivity、MainNavigator、
    MainPaneNavigation、MainIntent 仍在引用，删了要连带改 5 个核心文件。
  - RssScreen / RssViewModel / RssUiState：RSS Tab 页，已不在底部导航（不可达）。
  - VisibleWebView / RssJsExtensions：书籍网页、词典弹层、书源登录、WebJsExtensions
    复用的通用组件，删了会打断阅读核心。
  - data 层（RssSource/RssArticle 实体、DAO、Repository）：Room schema 不变，
    避免引入数据库迁移。

删除：RSS 阅读页、文章列表、书源管理/编辑/调试、订阅规则页、收藏页、
RSS 源导入对话框、RssSourceController（含 ContentProvider 与 Web API 的 RSS 端点）。
导航条目改成占位（进即退回），保证路由表仍完整。

深容错：锚点缺失只告警不中断，编译会让真实问题暴露；文件删除幂等。
"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(".")
changed = []
warnings = []


def patch(path, fn, label):
    p = ROOT / path
    if not p.is_file():
        print(f"PRUNE_SKIP {label}: {path} 不存在")
        return False
    src = p.read_text(encoding="utf-8")
    out = fn(src)
    if out is None:
        print(f"PRUNE_WARN {label}: 在 {path} 找不到锚点（跳过，由编译报错暴露）")
        warnings.append(label)
        return False
    if out == src:
        print(f"PRUNE_SAME {label}: {path} 已是目标状态")
        return False
    p.write_text(out, encoding="utf-8")
    print(f"PRUNE_EDIT {label}: {path}")
    changed.append(label)
    return True


def stub_entry(src, route, label):
    """把 entry<route> { ... } 整块替换成占位实现。用 4 空格缩进的 '}' 判块尾。"""
    head = f"entry<{route}> {{"
    i = src.find(head)
    if i < 0:
        print(f"PRUNE_WARN nav-{label}: 找不到 {head}")
        warnings.append(f"nav-{label}")
        return src
    if src[i : i + len(head) + 60].startswith("entry<%s> {\n        LaunchedEffect" % route):
        return src
    lines = src[i:].splitlines(True)
    end = None
    for idx in range(1, len(lines)):
        if lines[idx].rstrip("\n") == "    }":
            end = idx
            break
    if end is None:
        print(f"PRUNE_WARN nav-{label}: 找不到块尾")
        warnings.append(f"nav-{label}")
        return src
    print(f"PRUNE_ROUTE nav-{label}: {route} 原块 {len(lines[1:end])} 行")
    new_block = (
        "// 拾阅：%s 页面已移除（保留路由键，进入即退回上一层）\n"
        "    entry<%s> {\n"
        "        LaunchedEffect(Unit) { onNavigateBack() }\n"
        "    }\n" % (label, route)
    )
    return src[:i] + new_block + "".join(lines[end + 1 :])


# 1. 导航图：RSS 条目改占位
NAV = "app/src/main/java/io/legado/app/ui/main/MainNavGraph.kt"


def patch_nav(src):
    out = src
    for route in [
        "MainRouteRssSourceManage",
        "MainRouteRssSourceEdit",
        "MainRouteRssSourceDebug",
        "MainRouteRssSort",
        "MainRouteRssRead",
        "MainRouteRssFavorites",
        "MainRouteRuleSub",
    ]:
        out = stub_entry(out, route, route.replace("MainRoute", ""))
    kept = []
    for line in out.splitlines(True):
        if line.startswith("import io.legado.app.ui.rss.") and "MainRouteRss" not in line:
            print(f"PRUNE_IMPORT nav: {line.strip()}")
            continue
        if line.startswith("import io.legado.app.feature.rss."):
            print(f"PRUNE_IMPORT nav: {line.strip()}")
            continue
        kept.append(line)
    return "".join(kept)


patch(NAV, patch_nav, "nav-rss")


# 2. Koin：去掉 RSS ViewModel 注册与导入
KOIN = "app/src/main/java/io/legado/app/di/appModule.kt"
RSS_VMS = [
    "RssSourceImportViewModel",
    "RssSourceViewModel",
    "RssSourceEditViewModel",
    "RssSourceDebugViewModel",
    "RssSortViewModel",
    "RssArticlesViewModel",
    "ReadRssViewModel",
    "RssFavoritesViewModel",
    "RuleSubViewModel",
]


def patch_koin(src):
    if not any(v in src for v in RSS_VMS):
        return src
    kept = []
    for line in src.splitlines(True):
        if any(v in line for v in RSS_VMS):
            print(f"PRUNE_LINE koin: {line.strip()}")
            continue
        kept.append(line)
    return "".join(kept)


patch(KOIN, patch_koin, "koin-rss")


# 3. ContentProvider：摘掉 RSS 分支（两侧 when 都有 else，删行安全）
PROVIDER = "app/src/main/java/io/legado/app/api/ReaderProvider.kt"


def patch_provider(src):
    if "RssSourceController" not in src:
        return src
    lines = src.splitlines(True)
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if "-> values?.let" in line and "RssSource" in line:
            print(f"PRUNE_BLOCK provider: {line.strip()}")
            i += 3
            continue
        if (
            "RssSourceController" in line
            or 'authority, "rssSource' in line
            or 'authority, "rssSources' in line
        ):
            print(f"PRUNE_LINE provider: {line.strip()}")
            i += 1
            continue
        out.append(line)
        i += 1
    out_str = "".join(out)
    if "RssSourceController" in out_str:
        return None
    return out_str


patch(PROVIDER, patch_provider, "provider-rss")


# 4. Web API：摘掉 RSS 端点、调试 WS 与导入
KTOR = "app/src/main/java/io/legado/app/web/KtorServer.kt"


def patch_ktor(src):
    if "RssSource" not in src:
        return src
    lines = src.splitlines(True)
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if 'webSocket("/rssSourceDebug")' in line:
            print("PRUNE_BLOCK ktor: webSocket(/rssSourceDebug)")
            i += 3
            continue
        if "RssSourceController" in line or "RssSourceDebugWebSocket" in line:
            print(f"PRUNE_LINE ktor: {line.strip()}")
            i += 1
            continue
        out.append(line)
        i += 1
    out_str = "".join(out)
    if "RssSourceController" in out_str or "RssSourceDebugWebSocket" in out_str:
        return None
    return out_str


patch(KTOR, patch_ktor, "ktor-rss")


# 5. 文件关联导入：RSS 源导入对话框已删，打开 .rss 直接结束
def make_assoc_patch():
    def fn(src):
        if "RssSourceImportDialog" not in src:
            return src
        out = (
            "\n".join(
                l
                for l in src.splitlines()
                if "import io.legado.app.feature.rss.source.RssSourceImportDialog" not in l
            )
            + "\n"
        )
        out2 = re.sub(
            r"[ \t]*source\?\.let \{ RssSourceImportDialog\(it, onClose = ::finish\) \}",
            "        // 拾阅：RSS 源导入已移除\n        if (source != null) finish()",
            out,
        )
        if out2 == out:
            return None
        return out2

    return fn


patch(
    "app/src/main/java/io/legado/app/ui/association/FileAssociationActivity.kt",
    make_assoc_patch(),
    "assoc",
)
patch(
    "app/src/main/java/io/legado/app/ui/association/OnLineImportActivity.kt",
    make_assoc_patch(),
    "online",
)


# 6. 删除 RSS 页面层实现文件
DEL = [
    "app/src/main/java/io/legado/app/ui/rss/article/RssArticlesCompose.kt",
    "app/src/main/java/io/legado/app/ui/rss/article/RssArticlesRestoreState.kt",
    "app/src/main/java/io/legado/app/ui/rss/article/RssArticlesViewModel.kt",
    "app/src/main/java/io/legado/app/ui/rss/article/RssSortRouteScreen.kt",
    "app/src/main/java/io/legado/app/ui/rss/article/RssSortScreen.kt",
    "app/src/main/java/io/legado/app/ui/rss/article/RssSortViewModel.kt",
    "app/src/main/java/io/legado/app/ui/rss/favorites/RssFavoritesScreen.kt",
    "app/src/main/java/io/legado/app/ui/rss/favorites/RssFavoritesViewModel.kt",
    "app/src/main/java/io/legado/app/ui/rss/read/ReadRssViewModel.kt",
    "app/src/main/java/io/legado/app/ui/rss/read/RedirectPolicy.kt",
    "app/src/main/java/io/legado/app/ui/rss/read/RssReadRouteScreen.kt",
    "app/src/main/java/io/legado/app/ui/rss/read/RssReadWebController.kt",
    "app/src/main/java/io/legado/app/ui/rss/source/debug/RssSourceDebugContract.kt",
    "app/src/main/java/io/legado/app/ui/rss/source/debug/RssSourceDebugRoute.kt",
    "app/src/main/java/io/legado/app/ui/rss/source/debug/RssSourceDebugScreen.kt",
    "app/src/main/java/io/legado/app/ui/rss/source/debug/RssSourceDebugViewModel.kt",
    "app/src/main/java/io/legado/app/ui/rss/source/edit/RssSourceEditContract.kt",
    "app/src/main/java/io/legado/app/ui/rss/source/edit/RssSourceEditRoute.kt",
    "app/src/main/java/io/legado/app/ui/rss/source/edit/RssSourceEditScreen.kt",
    "app/src/main/java/io/legado/app/ui/rss/source/edit/RssSourceEditViewModel.kt",
    "app/src/main/java/io/legado/app/ui/rss/source/manage/RssSourceScreen.kt",
    "app/src/main/java/io/legado/app/ui/rss/source/manage/RssSourceViewModel.kt",
    "app/src/main/java/io/legado/app/ui/rss/subscription/RuleSubScreen.kt",
    "app/src/main/java/io/legado/app/ui/rss/subscription/RuleSubViewModel.kt",
    "app/src/main/java/io/legado/app/feature/rss/source/RssSourceImportDialog.kt",
    "app/src/main/java/io/legado/app/feature/rss/source/RssSourceImportViewModel.kt",
    "app/src/main/java/io/legado/app/api/controller/RssSourceController.kt",
    "app/src/main/java/io/legado/app/web/socket/RssSourceDebugWebSocket.kt",
]
removed = []
for f in DEL:
    p = ROOT / f
    if not p.exists():
        print(f"PRUNE_SAME rm-rss: {f} 已不存在")
        continue
    subprocess.run(["git", "rm", "-q", f], check=True)
    print(f"PRUNE_RM rm-rss: {f}")
    removed.append(f)

print(f"PRUNE_SUMMARY 改动 {len(changed)} 处，删除 {len(removed)} 文件，warnings={warnings}")

if not changed and not removed:
    print("PRUNE_NOOP 没有需要改动的文件")
    raise SystemExit(0)

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    [
        "git",
        "config",
        "user.email",
        "41898282+github-actions[bot]@users.noreply.github.com",
    ],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(
    ["git", "commit", "-m", "prune(batch2): 移除 RSS 页面层（保留路由键与通用 WebView 组件）"],
    check=True,
)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 2 已提交")
