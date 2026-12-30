#!/usr/bin/env python3
"""批次 18：修正语言过滤，恢复中文界面。

背景：批次 15 把过滤写成 listOf("zh")，只保留语言级 values-zh，
而本项目的简体中文在 values-zh-rCN 里（默认 values/ 是英文），
导致全部界面回退英文。这里改成同时保留 zh 与 zh-rCN。
幂等：已正确时直接跳过。
"""
import pathlib
import subprocess
import sys

GRADLE = pathlib.Path("app/build.gradle.kts")
WANT = 'localeFilters += listOf("zh", "zh-rCN")'


def run() -> int:
    if not GRADLE.is_file():
        print("PRUNE_SKIP 18: 找不到 app/build.gradle.kts")
        return 0

    src = GRADLE.read_text(encoding="utf-8")
    lines = src.splitlines(True)
    out = []
    hit = False
    changed = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("localeFilters"):
            hit = True
            if stripped == WANT:
                out.append(line)
            else:
                indent = line[: len(line) - len(line.lstrip())]
                out.append(indent + WANT + "\n")
                changed = True
            continue
        out.append(line)

    if not hit:
        print("PRUNE_SKIP 18: 未找到 localeFilters 行，保持原样")
        return 0

    if not changed:
        print("PRUNE_SAME 18: 语言过滤已是 zh + zh-rCN")
        return 0

    GRADLE.write_text("".join(out), encoding="utf-8")
    print("PRUNE_18: 语言过滤改为 listOf(\"zh\", \"zh-rCN\")")

    subprocess.run(["git", "add", "-A"], check=True)
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
    subprocess.run(
        ["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"],
        check=True,
    )
    subprocess.run(["git", "commit", "-m", "fix(i18n): 保留 values-zh-rCN，恢复中文界面"], check=True)
    subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
    subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
    return 0


if __name__ == "__main__":
    sys.exit(run())
