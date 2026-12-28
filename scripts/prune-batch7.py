#!/usr/bin/env python3
"""拾阅裁剪批次 7：隐藏有声书（音频书）入口。

只摘入口、不动物理层：书架点开音频书、书籍详情「听书」跳转都去掉，
音频书按普通书处理；`AudioPlayService` / `AudioPlay` / `MainRouteAudioPlay`
路由与播放器壳保留（无入口即不可达），避免牵动 51 个核心引用。

阅读页的「朗读」（ReadAloud / 系统 TTS）不动。
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
changed, removed, warnings = [], [], []

BASE = "app/src/main/java/io/legado/app/"
NAV = BASE + "ui/main/MainNavGraph.kt"
BIR = BASE + "ui/book/info/BookInfoRouteScreen.kt"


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


AUDIO_BRANCH = (
    "                } else if (book.isAudio) {\n"
    "                    onNavigateToRoute(\n"
    "                        MainRouteAudioPlay(\n"
    "                            bookUrl = book.bookUrl,\n"
    "                            sharedCoverKey = sharedCoverKey\n"
    "                        )\n"
    "                    )\n"
    "                } else if (book.shouldOpenMangaReader(showMangaUi)) {\n"
)

AUDIO_CALLBACK = (
    "            onOpenAudioPlay = { bookUrl, inBookshelf ->\n"
    "                onNavigateToRoute(\n"
    "                    MainRouteAudioPlay(\n"
    "                        bookUrl = bookUrl,\n"
    "                        inBookshelf = inBookshelf,\n"
    "                        sharedCoverKey = bookInfoCoverSharedElementKey(\n"
    "                            bookUrl,\n"
    "                            route.openRequestId\n"
    "                        ),\n"
    "                    )\n"
    "                )\n"
    "            },\n"
)


def patch_nav(src):
    out = src
    if AUDIO_BRANCH in out:
        out = out.replace(
            AUDIO_BRANCH,
            "                } else if (book.shouldOpenMangaReader(showMangaUi)) {\n",
            1,
        )
        print("PRUNE_BLOCK nav-bookshelf-audio-branch: 音频书改走普通阅读")
    elif "book.isAudio" in out:
        print("PRUNE_WARN nav-bookshelf-audio-branch: 结构不匹配")
        warnings.append("nav-bookshelf-audio-branch")
    if AUDIO_CALLBACK in out:
        out = out.replace(AUDIO_CALLBACK, "", 1)
        print("PRUNE_BLOCK nav-onopen-audioplay: 去掉听书回调")
    elif "onOpenAudioPlay" in out:
        print("PRUNE_WARN nav-onopen-audioplay: 结构不匹配")
        warnings.append("nav-onopen-audioplay")
    return out


patch(NAV, patch_nav, "nav-audio")


def patch_bir(src):
    out = src
    param = "    onOpenAudioPlay: (bookUrl: String, inBookshelf: Boolean) -> Unit = { _, _ -> },\n"
    if param in out:
        out = out.replace(param, "", 1)
        print("PRUNE_EDIT bir-param: 去掉 onOpenAudioPlay 参数")
    else:
        print("PRUNE_WARN bir-param: 找不到参数声明")
        warnings.append("bir-param")
    branch = (
        "                        effect.book.isAudio -> onOpenAudioPlay(\n"
        "                            effect.book.bookUrl,\n"
        "                            effect.inBookshelf\n"
        "                        )\n"
        "\n"
    )
    if branch in out:
        out = out.replace(branch, "", 1)
        print("PRUNE_BLOCK bir-audio-branch: 去掉详情页听书跳转")
    elif "isAudio -> onOpenAudioPlay" in out:
        print("PRUNE_WARN bir-audio-branch: 结构不匹配")
        warnings.append("bir-audio-branch")
    return out


patch(BIR, patch_bir, "book-info-audio")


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
subprocess.run(["git", "commit", "-m", "prune(batch7): 隐藏有声书入口"], check=True)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 7 已提交")
