#!/usr/bin/env python3
"""批次 13 修复：清掉 13a 漏掉的 pagerBottomBarState 调用，并让 SettingItem
走不带 indication 的 combinedClickable 重载（该重载不需要 interactionSource）。"""
from prune13_common import *


def run():
    warn = []

    p = APP + "/feature/explore/ExploreMainRoute.kt"
    src = read(p)
    src = drop(src, [["pagerBottomBarState?.reveal()"]], os.path.relpath(p, APP), warn)
    write(p, src)

    p = C + "/settingItem/SettingItem.kt"
    src = read(p)
    src = drop(src, [["indication = LocalIndication.current,"]], os.path.relpath(p, APP), warn)
    write(p, src)

    for w in warn:
        print("PRUNE_WARN 13F: " + w)
    subprocess.run(["git", "add", "-A"])
    subprocess.run(
        ["git", "commit", "-m", "prune(batch13-repair): 清掉残留调用与 combinedClickable 重载不匹配"]
    )
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(run())
