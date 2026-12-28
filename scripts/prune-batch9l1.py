#!/usr/bin/env python3
"""批次 9l1：删除引擎专属组件里零外部引用的文件（纯删，不改调用点）。

这 6 个文件在 9k 之后已经没有任何外部引用，只被同目录文件或彼此引用：
  coui/AppCouiFloatingActionButton.kt  coui/CouiControls.kt  coui/CouiPageBackdrop.kt
  coui/CouiSettingMenu.kt  mochi/MochiBackdropCompat.kt  mochi/MochiControls.kt
"""
import os
import subprocess
import sys

ROOT = "app/src/main/java/io/legado/app/ui/widget/components"

FILES = [
    "coui/AppCouiFloatingActionButton.kt",
    "coui/CouiControls.kt",
    "coui/CouiPageBackdrop.kt",
    "coui/CouiSettingMenu.kt",
    "mochi/MochiBackdropCompat.kt",
    "mochi/MochiControls.kt",
]


def main() -> int:
    removed = []
    for rel in FILES:
        path = os.path.join(ROOT, rel)
        if os.path.exists(path):
            os.remove(path)
            removed.append(rel)
    if not removed:
        print("PRUNE_SAME 9l1: 引擎专属零引用文件已删除")
        return 0
    print(f"PRUNE_9L1: 删除 {len(removed)} 个文件")
    for r in removed:
        print(f"  {r}")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l1): 删除 coui/mochi 零引用组件"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
