#!/usr/bin/env python3
"""批次 22：软件内版本号与安装包同步。

发布 tag 是 `v0.1.<github.run_number>`，而 versionName 一直取 gradle 里的
`projectVersionName`（上游的 3.x.y），所以“关于”页看到的号和下载的包对不上。
这里让 versionName 优先读 CI 的 GITHUB_RUN_NUMBER，拼成与 tag 完全相同的
`v0.1.<run_number>`；非 CI 构建仍退回 APP_VERSION_NAME / projectVersionName。
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(".")
GRADLE = ROOT / "app/build.gradle.kts"

OLD = '        versionName = System.getenv("APP_VERSION_NAME") ?: projectVersionName\n'
NEW = '''        versionName = System.getenv("APP_VERSION_NAME")
            ?: System.getenv("GITHUB_RUN_NUMBER")
                ?.takeIf { it.isNotBlank() }
                ?.let { "v0.1.$it" }
            ?: projectVersionName
'''
MARK = 'System.getenv("GITHUB_RUN_NUMBER")'


def read(p: pathlib.Path) -> str:
    return p.read_text(encoding="utf-8") if p.is_file() else ""


def run() -> int:
    src = read(GRADLE)
    if not src:
        print("PRUNE_WARN 22: app/build.gradle.kts 不存在")
        return 0
    if MARK in src:
        print("PRUNE_SAME 22: 版本号已跟随 GITHUB_RUN_NUMBER")
        return 0
    if OLD not in src:
        print("PRUNE_WARN 22: 找不到 versionName 赋值行")
        return 0
    GRADLE.write_text(src.replace(OLD, NEW, 1), encoding="utf-8")
    print("PRUNE_22: 写入 " + str(GRADLE))

    subprocess.run(["git", "add", "-A"], check=True)
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
    subprocess.run(
        ["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"],
        check=True,
    )
    subprocess.run(["git", "commit", "-m", "chore(version): 应用内版本号跟随发布 tag v0.1.<run>（批次 22）"], check=True)
    subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
    subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
    return 0


if __name__ == "__main__":
    sys.exit(run())
