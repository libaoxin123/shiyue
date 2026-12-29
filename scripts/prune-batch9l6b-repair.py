#!/usr/bin/env python3
"""批次 9l6b-repair：补回 `rememberMochiOverlayBackdrop`。

9l6b 删 `MochiBackdropRegistry.kt` 时只查了 `MochiBackdropRegistry` 与
`LocalMochiBackdropRegistry` 两个名字，漏掉了同文件里的
`rememberMochiOverlayBackdrop`（`MochiPopover` 还在用）。

`LocalMochiBackdropRegistry` 自 9l4e 起已无人 provide，所以这个 helper 现在只剩
「沿用底层 Mochi backdrop、打开期间固定同一值」一层含义，单独放一个极小的文件即可。
真正的收尾（`MochiPopover` 本身也是死分支）放到 9l6d。
"""
import os
import subprocess
import sys

TARGET = "app/src/main/java/io/legado/app/ui/theme/MochiOverlayBackdrop.kt"

CONTENT = '''package io.legado.app.ui.theme

import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import ui.feice.mochi.effect.glass.LocalMochiBackdrop
import ui.feice.mochi.effect.glass.MochiBackdrop

/**
 * 浮层自己不开新的采样源：沿用底层已经记录好的 Mochi backdrop。
 * 打开期间固定同一个值，避免浮层重建时把自己拍进去。
 */
@Composable
internal fun rememberMochiOverlayBackdrop(visible: Boolean): MochiBackdrop? {
    val source = LocalMochiBackdrop.current
    return remember(visible) { source }
}
'''


def main():
    if os.path.exists(TARGET):
        print("PRUNE_SAME 9l6b-repair: helper 已存在")
        return 0

    open(TARGET, "w", encoding="utf-8").write(CONTENT)
    print(f"PRUNE_9L6B_REPAIR: 补回 {TARGET.rsplit('/', 1)[-1]}（{len(CONTENT.splitlines())} 行）")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l6b-repair): 补回 rememberMochiOverlayBackdrop"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
