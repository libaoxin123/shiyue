#!/usr/bin/env python3
"""拾阅批次 9b：回滚 9a 误伤的四个主题文件。

9a 第一版按行截断 ThemeColorSchemeOverride.kt，把同文件末尾的
animateColorSchemeAsState / toMiuixMonetMode 一起删了，又删了
CouiTheme / MochiTheme / OxygenTheme（其中有 LocalMochiScrollBlurProgress）。
本批把四个文件从 batch8a（d440a1e5）原样恢复，保证编译回到绿。
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
BASE = "app/src/main/java/io/legado/app/ui/theme/"
BASE_COMMIT = "d440a1e5"
PATHS = [
    BASE + "ThemeColorSchemeOverride.kt",
    BASE + "CouiTheme.kt",
    BASE + "MochiTheme.kt",
    BASE + "OxygenTheme.kt",
]


def have_commit(rev):
    return (
        subprocess.run(
            ["git", "cat-file", "-e", rev + "^{commit}"],
            capture_output=True,
        ).returncode
        == 0
    )


if not have_commit(BASE_COMMIT):
    print(f"PRUNE_INFO 历史提交 {BASE_COMMIT} 不在本地，尝试补回")
    subprocess.run(["git", "fetch", "--unshallow", "origin", "main"], check=False)
    if not have_commit(BASE_COMMIT):
        subprocess.run(["git", "fetch", "--depth=200", "origin", "main"], check=False)

if not have_commit(BASE_COMMIT):
    print(f"PRUNE_WARN restore: 历史提交 {BASE_COMMIT} 不可达，跳过")
    raise SystemExit(0)

# 已经一致就什么都不做
probe = subprocess.run(
    ["git", "diff", "--quiet", BASE_COMMIT, "--", *PATHS],
    capture_output=True,
)
diff_code = probe.returncode
if diff_code == 0:
    print("PRUNE_SAME restore: 四个主题文件与基线一致")
    raise SystemExit(0)

subprocess.run(["git", "checkout", BASE_COMMIT, "--", *PATHS], check=True)
print("PRUNE_RESTORE " + ", ".join(pathlib.Path(p).name for p in PATHS))

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    ["git", "config", "user.email",
     "41898282+github-actions[bot]@users.noreply.github.com"],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(["git", "commit", "-m", "prune(batch9b): 回滚 9a 误删的主题文件"], check=True)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 9b 已提交")
