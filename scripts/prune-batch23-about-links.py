#!/usr/bin/env python3
"""批次 23：关于页里的「开发人员」等项目链接指向自己的仓库。

原先 AboutScreen / MiuixAboutScreen 里的项目主页、GitHub、开发人员三处都指向
上游 HapeLee/legado-with-MD3；改为本仓库 libaoxin123/shiyue。
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(".")
UPSTREAM = "https://github.com/HapeLee/legado-with-MD3"
MINE = "https://github.com/libaoxin123/shiyue"
TARGETS = [
    ROOT / "app/src/main/java/io/legado/app/ui/about/AboutScreen.kt",
    ROOT / "app/src/main/java/io/legado/app/ui/about/MiuixAboutScreen.kt",
]
MARK = MINE


def run() -> int:
    changed = []
    for path in TARGETS:
        if not path.is_file():
            print("PRUNE_WARN 23: 缺少 " + str(path))
            continue
        src = path.read_text(encoding="utf-8")
        if MARK in src:
            print("PRUNE_SAME 23: " + path.name + " 已指向本仓库")
            continue
        n = src.count(UPSTREAM)
        if n == 0:
            print("PRUNE_WARN 23: " + path.name + " 找不到上游链接")
            continue
        path.write_text(src.replace(UPSTREAM, MINE), encoding="utf-8")
        changed.append(path.name + " x" + str(n))
        print("PRUNE_23: " + path.name + " 替换 " + str(n) + " 处")

    if not changed:
        return 0

    subprocess.run(["git", "add", "-A"], check=True)
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
    subprocess.run(
        ["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"],
        check=True,
    )
    subprocess.run(["git", "commit", "-m", "feat(about): 关于页开发人员/项目链接指向本仓库（批次 23）"], check=True)
    subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
    subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
    return 0


if __name__ == "__main__":
    sys.exit(run())
