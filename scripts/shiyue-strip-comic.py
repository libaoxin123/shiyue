#!/usr/bin/env python3
"""删除漫画本地引擎（engine=comic flavor）。

拾阅只保留阅读 + 在线漫画阅读，不再内置 ONNX Runtime / ML Kit 模型，
因此整体去掉 comic 维度与它的源集、依赖、proguard 配置：
  - app/src/comic（本地 OCR/气泡检测/重绘等 12 个文件 + 11MB ONNX 模型）
  - app/src/testComic、app/src/androidTestComic
  - app/proguard-manga-engine.pro
  - app/build.gradle.kts 中的 create("comic") 与 comicImplementation 依赖

core 维度自带 MangaEngineModule（UnavailableMangaLocalEngine 装配），
删掉 comic 后 variant 名仍是 appCoreDebug，构建脚本无需改动。
"""
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GRADLE = ROOT / "app/build.gradle.kts"

TARGETS = [
    "app/src/comic",
    "app/src/testComic",
    "app/src/androidTestComic",
    "app/proguard-manga-engine.pro",
]


def _match_brace(text: str, i: int) -> int:
    depth = 0
    while i < len(text):
        ch = text[i]
        if ch == '"':
            i += 1
            while i < len(text):
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == '"':
                    break
                i += 1
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return -1


def strip_flavor() -> bool:
    text = GRADLE.read_text(encoding="utf-8")
    original = text
    key = 'create("comic")'
    idx = text.find(key)
    if idx != -1:
        open_idx = text.find("{", idx)
        end = _match_brace(text, open_idx)
        start = text.rfind("\n", 0, idx) + 1
        probe = start
        for _ in range(2):
            prev_start = text.rfind("\n", 0, probe - 1) + 1
            if text[prev_start:probe].lstrip().startswith("//"):
                start = prev_start
                probe = prev_start
            else:
                break
        if end != -1 and end < len(text) and text[end] == "\n":
            end += 1
        text = text[:start] + text[end:]

    kept = []
    for line in text.splitlines(keepends=True):
        stripped = line.strip()
        if stripped.startswith('"comicImplementation"'):
            continue
        if stripped.startswith("//") and ("漫画增强版" in stripped or "仅 comic" in stripped):
            continue
        kept.append(line)
    text = "".join(kept)

    if text != original:
        GRADLE.write_text(text, encoding="utf-8")
        return True
    return False


def main() -> int:
    gradle_changed = strip_flavor()
    removed = []
    for rel in TARGETS:
        path = ROOT / rel
        if path.is_dir():
            shutil.rmtree(path)
            removed.append(rel + "/")
        elif path.is_file():
            path.unlink()
            removed.append(rel)

    if gradle_changed:
        print("DONE  gradle      去掉 comic flavor 与 comicImplementation 依赖")
    else:
        print("OK    gradle      已是精简状态")
    for rel in removed:
        print(f"DONE  removed     {rel}")

    if not (gradle_changed or removed):
        print("-- 无改动")
        return 0

    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], cwd=ROOT, check=True)
    subprocess.run(
        ["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(["git", "add", "-A"], cwd=ROOT, check=True)
    subprocess.run(["git", "commit", "-m", "prune: 删除漫画本地引擎（comic flavor）"], cwd=ROOT, check=True)
    subprocess.run(["git", "pull", "--rebase", "origin", "main"], cwd=ROOT, check=False)
    subprocess.run(["git", "push", "origin", "HEAD:main"], cwd=ROOT, check=False)
    print("-- 已提交并推送")
    return 0


if __name__ == "__main__":
    sys.exit(main())
