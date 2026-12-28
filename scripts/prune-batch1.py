#!/usr/bin/env python3
"""拾阅裁剪批次 1：移除视频播放。

策略：保留 MainRouteVideoPlay 路由类（MainActivity、书源入口、RSS 页面还在引用），
把导航条目改成占位（进即返回），删掉播放器三个实现文件、Koin 注册，
并把 MainActivity 里画中画入口一并摘掉。
深容错：锚点缺失只告警不中断（编译会让真实问题暴露）；删除文件幂等。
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
        print(f"PRUNE_WARN {label}: 在 {path} 找不到锚点（跳过，由编译报错蓝底）")
        warnings.append(label)
        return False
    if out == src:
        print(f"PRUNE_SAME {label}: {path} 已是目标状态")
        return False
    p.write_text(out, encoding="utf-8")
    print(f"PRUNE_EDIT {label}: {path}")
    changed.append(label)
    return True


# 1. MainNavGraph：视频路由条目改成占位
NAV = "app/src/main/java/io/legado/app/ui/main/MainNavGraph.kt"

def patch_nav(src):
    if "entry<MainRouteVideoPlay> {\n        LaunchedEffect(Unit) { onNavigateBack() }" in src:
        return src
    anchor = "entry<MainRouteVideoPlay> {"
    i = src.find(anchor)
    if i < 0:
        return None
    j = src.find("\n    entry<", i + 1)
    if j < 0:
        return None
    stub = (
        "// 拾阅：视频播放已移除。路由保留占位（MainActivity、书源入口仍引用该路由类型），"
        "进入即退回上一层。\n"
        "    entry<MainRouteVideoPlay> {\n"
        "        LaunchedEffect(Unit) { onNavigateBack() }\n"
        "    }"
    )
    # 保留行首缩进
    src = src[:i].rstrip(" \n") + "\n    " + stub + src[j:]
    src = src.replace("import io.legado.app.ui.book.video.VideoPlayerScreen\n", "")
    return src


patch(NAV, patch_nav, "nav-video-stub")


# 2. Koin 模块：去掉 VideoPlayerViewModel 注册
KOIN = "app/src/main/java/io/legado/app/di/appModule.kt"

def patch_koin(src):
    if "VideoPlayerViewModel" not in src:
        return src
    out = src.replace("import io.legado.app.ui.book.video.VideoPlayerViewModel\n", "")
    out = re.sub(r"\n\s*viewModelOf\(\(::VideoPlayerViewModel\)\)", "", out)
    out = out.replace("viewModelOf(::VideoPlayerViewModel)\n", "")
    out = "\n".join(l for l in out.splitlines() if "VideoPlayerViewModel" not in l)
    if "VideoPlayerViewModel" in out:
        return None
    return out


patch(KOIN, patch_koin, "koin-video")


# 3. MainActivity：去掉画中画入口（按行删，不依赖上下文块形状）
MAIN_ACT = "app/src/main/java/io/legado/app/ui/main/MainActivity.kt"

def patch_main_activity(src):
    if "enterVideoPip" not in src:
        return src
    lines = src.splitlines(True)
    kept = [
        l for l in lines
        if "enterVideoPip" not in l
    ]
    out = "".join(kept)
    # 画中画守卫在调用点旁边，删完调用后只剩两个无副作用 early-return；保留无害。
    if "enterVideoPip" in out:
        return None
    return out


patch(MAIN_ACT, patch_main_activity, "main-activity-pip")


# 4. 阅读菜单：默认启用的按钮去掉「朗读」
BTN = "app/src/main/java/io/legado/app/ui/book/read/ReadButtonConfigDelegate.kt"

def patch_buttons(src):
    anchor = "internal val DEFAULT_ENABLED_READ_BUTTON_IDS = setOf("
    i = src.find(anchor)
    if i < 0:
        return None
    j = src.find(")", i)
    if j < 0:
        return None
    inner = src[i:j]
    if '"read_aloud"' not in inner:
        return src
    new_inner = inner.replace("    \"read_aloud\",\n", "")
    return src[:i] + new_inner + src[j:]


patch(BTN, patch_buttons, "default-buttons")


# 5. 删除视频播放三个实现文件
VIDEO_FILES = [
    "app/src/main/java/io/legado/app/ui/book/video/VideoPlayerContract.kt",
    "app/src/main/java/io/legado/app/ui/book/video/VideoPlayerScreen.kt",
    "app/src/main/java/io/legado/app/ui/book/video/VideoPlayerViewModel.kt",
]
removed = []
for f in VIDEO_FILES:
    p = ROOT / f
    if not p.exists():
        print(f"PRUNE_SAME rm-video: {f} 已不存在")
        continue
    subprocess.run(["git", "rm", "-q", f], check=True)
    print(f"PRUNE_RM rm-video: {f}")
    removed.append(f)

if not changed and not removed:
    print("PRUNE_NOOP 没有需要改动的文件")
    raise SystemExit(0)

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    [
        "git", "config", "user.email",
        "41898282+github-actions[bot]@users.noreply.github.com",
    ],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(
    ["git", "commit", "-m", "prune(batch1): 移除视频播放与阅读菜单默认朗读按钮"],
    check=True,
)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 1 已提交，warnings=" + str(warnings))
