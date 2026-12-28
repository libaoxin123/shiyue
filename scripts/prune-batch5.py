#!/usr/bin/env python3
"""拾阅裁剪批次 5：移除 AI 设置页（服务商 / 模型 / 提示词 / 章节摘要配置）。

AI 聊天页已在批次 4 移除，AI 设置页只剩设置搜索还能摸到；纯阅读器不需要
「配服务商、填 Key、调温度」这一套。同步收敛翻译：引擎只留 Google，
摘掉「应用 AI 接口」（它唯一的用途就是打开被删的 AI 设置页）。

删除 15 文件（ui/config/ai/**），清 5 个路由、5 个 ViewModel 注册、
设置搜索里 9 条 AI 条目、3 个 SettingsSearchPage 枚举值与相关跳转分支。
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
changed, removed, warnings = [], [], []

NAV = "app/src/main/java/io/legado/app/ui/main/MainNavGraph.kt"
NAVKEY = "app/src/main/java/io/legado/app/ui/main/MainNavKey.kt"
NAVIGATOR = "app/src/main/java/io/legado/app/ui/main/MainNavigator.kt"
CATALOG = "app/src/main/java/io/legado/app/feature/settings/search/SettingsSearchCatalog.kt"
KOIN = "app/src/main/java/io/legado/app/di/appModule.kt"
CONFIGNAV = "app/src/main/java/io/legado/app/ui/config/ConfigNavScreen.kt"
TRANSSET = "app/src/main/java/io/legado/app/ui/config/translation/TranslationConfigScreen.kt"
TRANSCONST = "app/src/main/java/io/legado/app/domain/model/TranslationConstants.kt"
PREFS = "app/src/main/java/io/legado/app/data/repository/FeatureSettingsRepositories.kt"
MANGA = "app/src/main/java/io/legado/app/feature/settings/manga/MangaConfigScreen.kt"

ROUTES = [
    "MainRouteSettingsAi",
    "MainRouteSettingsAiSummary",
    "MainRouteSettingsAiPrompt",
    "MainRouteSettingsAiProviderEdit",
    "MainRouteSettingsAiModelEdit",
]


def patch(path, fn, label):
    p = ROOT / path
    if not p.is_file():
        print(f"PRUNE_SKIP {label}: {path} 不存在")
        return
    src = p.read_text(encoding="utf-8")
    out = fn(src)
    if out is None:
        print(f"PRUNE_WARN {label}: 找不到锚点（由编译报错暴露）")
        warnings.append(label)
        return
    if out == src:
        print(f"PRUNE_SAME {label}: 已是目标状态")
        return
    p.write_text(out, encoding="utf-8")
    print(f"PRUNE_EDIT {label}")
    changed.append(label)


def drop_block(src, head, label):
    i = src.find(head)
    if i < 0:
        print(f"PRUNE_WARN {label}: 找不到锚点")
        warnings.append(label)
        return src
    indent = len(head) - len(head.lstrip(" "))
    lines = src[i:].splitlines(True)
    for idx in range(1, len(lines)):
        if lines[idx].rstrip("\n") == " " * indent + "}":
            print(f"PRUNE_BLOCK {label}: {idx + 1} 行")
            return src[:i] + "".join(lines[idx + 1:])
    print(f"PRUNE_WARN {label}: 找不到块尾")
    warnings.append(label)
    return src


# ---------- 导航图 ----------
def patch_nav(src):
    out = src
    for route in ROUTES:
        out = drop_block(out, f"    entry<{route}> {{", "nav-" + route)
    for page in ("Ai", "AiSummary", "AiPrompt"):
        out = drop_block(out, f"        SettingsSearchPage.{page} -> {{", "when-" + page)
    for arg in (
        "            onNavigateToAi = { pushRoute(MainRouteSettingsAi) },\n",
        "                onOpenAiSettings = { pushRoute(MainRouteSettingsAi) },\n",
    ):
        if arg in out:
            out = out.replace(arg, "", 1)
            print("PRUNE_LINE nav:", arg.strip()[:60])
    old = (
        "            TranslationConfigRouteScreen(\n"
        "                onBackClick = { onNavigateBack() },\n"
        "                onNavigateToAi = { pushRoute(MainRouteSettingsAi) }\n"
        "            )\n"
    )
    new = (
        "            TranslationConfigRouteScreen(\n"
        "                onBackClick = { onNavigateBack() }\n"
        "            )\n"
    )
    if old in out:
        out = out.replace(old, new, 1)
        print("PRUNE_LINE nav: 翻译页不再传 onNavigateToAi")
    return "".join(
        l for l in out.splitlines(True)
        if not l.startswith("import io.legado.app.ui.config.ai.")
    )


patch(NAV, patch_nav, "nav-aisettings")


# ---------- 路由键 ----------
def patch_navkey(src):
    out = src
    for obj in (
        "MainRouteSettingsAi : MainRoute",
        "MainRouteSettingsAiSummary : MainRoute",
        "MainRouteSettingsAiPrompt : MainRoute",
    ):
        block = "@Serializable\ndata object " + obj + "\n\n"
        if block in out:
            out = out.replace(block, "", 1)
            print("PRUNE_LINE navkey:", obj)
    for cls in ("MainRouteSettingsAiProviderEdit", "MainRouteSettingsAiModelEdit"):
        head = f"data class {cls}("
        i = out.find(head)
        if i < 0:
            print(f"PRUNE_WARN navkey-{cls}: 找不到")
            warnings.append(cls)
            continue
        start = out.rfind("@Serializable", 0, i)
        lines = out[i:].splitlines(True)
        end = None
        for idx in range(1, len(lines)):
            if lines[idx].rstrip("\n") == ") : MainRoute":
                end = idx
                break
        if start < 0 or end is None:
            print(f"PRUNE_WARN navkey-{cls}: 找不到块尾")
            warnings.append(cls)
            continue
        tail = i + sum(len(l) for l in lines[: end + 1])
        out = out[:start].rstrip("\n") + "\n\n" + out[tail:].lstrip("\n")
        print("PRUNE_BLOCK navkey:", cls)
    for c in (
        '    const val ROUTE_SETTINGS_AI = "settings/ai"\n',
        '    const val ROUTE_SETTINGS_AI_SUMMARY = "settings/ai/summary"\n',
        '    const val ROUTE_SETTINGS_AI_PROMPT = "settings/ai/prompt"\n',
    ):
        if c in out:
            out = out.replace(c, "", 1)
            print("PRUNE_LINE navkey:", c.strip())
    return out


patch(NAVKEY, patch_navkey, "navkey-aisettings")


# ---------- 导航器 ----------
DROP_LINES = {
    "currentRoute == MainRouteSettingsAi ||",
    "backStack.add(MainRouteSettingsAi)",
    "MainRouteSettingsAi,",
    "is MainRouteSettingsAiProviderEdit,",
    "is MainRouteSettingsAiModelEdit,",
    "MainRouteSettingsAiSummary,",
    "MainRouteSettingsAiPrompt,",
    "MainRouteConst.ROUTE_SETTINGS_AI -> MainRouteSettingsAi",
}


def patch_navigator(src):
    lines = src.splitlines(True)
    out = [l for l in lines if l.strip() not in DROP_LINES]
    if len(out) == len(lines):
        return src
    print(f"PRUNE_LINE navigator: 删 {len(lines) - len(out)} 行")
    return "".join(out)


patch(NAVIGATOR, patch_navigator, "navigator-aisettings")


# ---------- 设置搜索目录 ----------
def patch_catalog(src):
    lines = src.splitlines(True)
    out, hit = [], 0
    for line in lines:
        s = line.strip()
        if (
            "SettingsSearchPage.Ai," in s
            or "SettingsSearchPage.AiSummary," in s
            or "SettingsSearchPage.AiPrompt," in s
            or s.startswith('Ai("ai",')
            or s.startswith('AiSummary("summary",')
            or s.startswith('AiPrompt("prompt",')
        ):
            hit += 1
            continue
        out.append(line)
    if not hit:
        return src
    print(f"PRUNE_LINE catalog: 删 {hit} 条 AI 条目")
    return "".join(out)


patch(CATALOG, patch_catalog, "catalog-ai")


# ---------- Koin ----------
def patch_koin(src):
    lines = src.splitlines(True)
    out, hit = [], 0
    for line in lines:
        s = line.strip()
        if s.startswith("import io.legado.app.ui.config.ai.") or s in (
            "viewModelOf(::AiConfigViewModel)",
            "viewModelOf(::AiModelEditViewModel)",
            "viewModelOf(::AiProviderEditViewModel)",
            "viewModelOf(::AiPromptConfigViewModel)",
            "viewModelOf(::AiSummaryConfigViewModel)",
        ):
            hit += 1
            continue
        out.append(line)
    if not hit:
        return src
    print(f"PRUNE_LINE koin: 删 {hit} 行")
    return "".join(out)


patch(KOIN, patch_koin, "koin-aisettings")


# ---------- 设置主页 ----------
def patch_confignav(src):
    line = "    onNavigateToAi: () -> Unit,\n"
    if line not in src:
        return src
    print("PRUNE_LINE confignav: 删 onNavigateToAi 参数")
    return src.replace(line, "", 1)


patch(CONFIGNAV, patch_confignav, "confignav-ai")


# ---------- 翻译设置页 ----------
def patch_transset(src):
    out = src
    for line in ("    onNavigateToAi: () -> Unit,\n", "        onNavigateToAi = onNavigateToAi,\n"):
        if line in out:
            n = out.count(line)
            out = out.replace(line, "")
            print(f"PRUNE_LINE transset: 删 {n} 处 {line.strip()}")
    out = drop_block(
        out,
        "            if (settings.provider == TranslationConstants.PROVIDER_APP_AI) {",
        "transset-ai-section",
    )
    if "onNavigateToAi" in out:
        print("PRUNE_WARN transset: 仍残留 onNavigateToAi")
        warnings.append("transset-residual")
    return out


patch(TRANSSET, patch_transset, "transset-ai")


# ---------- 翻译引擎收敛 ----------
def patch_transconst(src):
    old = (
        '    val providerDisplayNames = listOf("Google Translate", "应用 AI 接口")\n'
        "    val providerValues = listOf(PROVIDER_GOOGLE, PROVIDER_APP_AI)\n"
    )
    new = (
        '    val providerDisplayNames = listOf("Google Translate")\n'
        "    val providerValues = listOf(PROVIDER_GOOGLE)\n"
    )
    if old not in src:
        return src
    print("PRUNE_LINE transconst: 只保留 Google")
    return src.replace(old, new, 1)


patch(TRANSCONST, patch_transconst, "transconst-ai")


# ---------- 旧偏好兼容 ----------
def patch_prefs(src):
    old = (
        "        provider = if (storedProvider == TranslationConstants.PROVIDER_OPENAI) {\n"
        "            TranslationConstants.PROVIDER_APP_AI\n"
        "        } else {\n"
        "            storedProvider\n"
        "        },\n"
    )
    new = (
        "        provider = if (\n"
        "            storedProvider == TranslationConstants.PROVIDER_OPENAI ||\n"
        "            storedProvider == TranslationConstants.PROVIDER_APP_AI\n"
        "        ) {\n"
        "            TranslationConstants.PROVIDER_GOOGLE\n"
        "        } else {\n"
        "            storedProvider\n"
        "        },\n"
    )
    if old not in src:
        return src
    print("PRUNE_LINE prefs: 旧 openai/app_ai 回落到 Google")
    return src.replace(old, new, 1)


patch(PREFS, patch_prefs, "prefs-ai")


# ---------- 漫画设置页 ----------
def patch_manga(src):
    out = src
    n = out.count("    onOpenAiSettings: () -> Unit,\n")
    out = out.replace("    onOpenAiSettings: () -> Unit,\n", "")
    out = out.replace(
        "onBackClick, onOpenAiSettings, onOpenCacheSettings",
        "onBackClick, onOpenCacheSettings",
    )
    if n:
        print(f"PRUNE_LINE manga: 删 {n} 处 onOpenAiSettings")
    if "onOpenAiSettings" in out:
        print("PRUNE_WARN manga: 仍残留 onOpenAiSettings")
        warnings.append("manga-residual")
    return out


patch(MANGA, patch_manga, "manga-ai")


# ---------- 删除文件 ----------
DEL = [
    "AiConfigContract.kt", "AiConfigScreen.kt", "AiConfigViewModel.kt",
    "AiModelEditContract.kt", "AiModelEditScreen.kt", "AiModelEditViewModel.kt",
    "AiProviderEditContract.kt", "AiProviderEditScreen.kt", "AiProviderEditViewModel.kt",
    "prompt/AiPromptConfigContract.kt", "prompt/AiPromptConfigScreen.kt",
    "prompt/AiPromptConfigViewModel.kt",
    "summary/AiSummaryConfigContract.kt", "summary/AiSummaryConfigScreen.kt",
    "summary/AiSummaryConfigViewModel.kt",
]
for name in DEL:
    rel = "app/src/main/java/io/legado/app/ui/config/ai/" + name
    if not (ROOT / rel).exists():
        print(f"PRUNE_SAME rm-ai: {name}")
        continue
    subprocess.run(["git", "rm", "-q", rel], check=True)
    print(f"PRUNE_RM rm-ai: {name}")
    removed.append(rel)

print(f"PRUNE_SUMMARY 改动 {len(changed)} 处，删除 {len(removed)} 文件，warnings={warnings}")
if not changed and not removed:
    print("PRUNE_NOOP 没有需要改动的文件")
    raise SystemExit(0)

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    ["git", "config", "user.email",
     "41898282+github-actions[bot]@users.noreply.github.com"],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(
    ["git", "commit", "-m", "prune(batch5): 移除 AI 设置页，翻译引擎收敛为 Google"],
    check=True,
)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 5 已提交")
