#!/usr/bin/env python3
"""拾阅裁剪批次 1：移除视频播放。

策略：保留 MainRouteVideoPlay 路由类（MainActivity、书源入口、RSS 页面还在引用），
把导航条目改成占位（进即返回），删掉播放器三个实现文件、Koin 注册，
并把 MainActivity 里画中画入口一并摘掉。
幂等：重复执行不会报错；锚点找不到就判失败，让 CI 红掉而不是默默改错。
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(".")
changed = []
failed = []


def patch(path, fn, label):
    p = ROOT / path
    if not p.is_file():
        print(f"PRUNE_SKIP {label}: {path} 不存在")
        return False
    src = p.read_text(encoding="utf-8")
    out = fn(src)
    if out is None:
        print(f"PRUNE_FAIL {label}: 在 {path} 找不到锚点")
        failed.append(label)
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
    anchor = "    entry<MainRouteVideoPlay> { route ->"
    i = src.find(anchor)
    if i < 0:
        return None
    j = src.find("\n    entry<", i + 1)
    if j < 0:
        return None
    stub = (
        "    // 拾阅：视频播放已移除。路由保留占位（MainActivity、书源入口仍引用该路由类型），"
        "进入即退回上一层。\n"
        "    entry<MainRouteVideoPlay> {\n"
        "        LaunchedEffect(Unit) { onNavigateBack() }\n"
        "    }"
    )
    src = src[:i] + stub + src[j:]
    src = src.replace(
        "import io.legado.app.ui.book.video.VideoPlayerScreen\n", ""
    )
    return src


patch(NAV, patch_nav, "nav-video-stub")


# 2. Koin 模块：去掉 VideoPlayerViewModel 注册
KOIN = "app/src/main/java/io/legado/app/di/appModule.kt"

def patch_koin(src):
    if "VideoPlayerViewModel" not in src:
        return src
    out = src.replace("import io.legado.app.ui.book.video.VideoPlayerViewModel\n", "")
    out = out.replace("    viewModelOf(::VideoPlayerViewModel)\n", "")
    if "VideoPlayerViewModel" in out:
        return None
    return out


patch(KOIN, patch_koin, "koin-video")


# 3. MainActivity：去掉画中画入口
MAIN_ACT = "app/src/main/java/io/legado/app/ui/main/MainActivity.kt"

def patch_main_activity(src):
    if "enterVideoPip" not in src:
        return src
    out = src.replace("import io.legado.app.ui.book.video.enterVideoPip\n", "")
    out = re.sub(
        r"\n        if \(!isVideoRouteOnTop\) return\n"
        r"        if \(!VideoPlay\.state\.value\.isPlaying\) return\n"
        r"        enterVideoPip\(\)\n",
        "\n",
        out,
    )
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

if failed:
    print("PRUNE_ABORT 有锚点未命中：" + ", ".join(failed))
    sys.exit(1)

if not changed and not removed:
    print("PRUNE_NOOP 没有需要改动的文件")
    sys.exit(0)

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
print("PRUNE_DONE 批次 1 已提交")
