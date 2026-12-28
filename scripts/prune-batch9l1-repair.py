#!/usr/bin/env python3
"""批次 9l1-repair：补回 9l1 误删后仍被外部引用的两个声明。

9l1 的「零外部引用」判断漏掉了 `internal val` 与 `Modifier.扩展函数` 两种声明形式：
  - `LocalCouiPageBackdrop`（原 coui/CouiPageBackdrop.kt）被 AppScaffold、SelectionBottomBar 使用；
  - `Modifier.keyboardClick`（原 mochi/MochiControls.kt 末尾）被 ValueStepper 使用。
同文件里的 AppCouiSwitch/AppCouiSlider/AppMochi* 系列确实无人调用，随文件删除即可。
这里只把这两个声明重新落盘，内容与上游一致。
"""
import os
import subprocess
import sys

ROOT = "app/src/main/java/io/legado/app"

BACKDROP = """package io.legado.app.ui.widget.components.coui

import androidx.compose.runtime.staticCompositionLocalOf
import com.itos.coui.backdrop.CouiBackdrop

/**
 * 由 `AppScaffold` 只在「独立栏位」提供的页面内容采样源：FAB 栏位与页面级浮层（`overlay`）栏位。
 *
 * 该采样源绑定在正文根节点上，因此**栏位里的内容不会进入采样结果**——这正是它可用的前提：
 * COUI 的玻璃材质会把源图层画进自己的 patch，采样源一旦包含消费者自身，源图层就成为自己的
 * 子节点，hwui 的 `prepareTree` 会无限递归直到 RenderThread 栈溢出（native 闪退）。
 * 正文自己（`content` 槽位）读不到这个 Local，不能拿它给自己的浮层取样。
 *
 * 页面未创建采样源（无顶栏、未启用模糊、原生采样不可用）时为 null，调用方须降级为实色。
 */
internal val LocalCouiPageBackdrop = staticCompositionLocalOf<CouiBackdrop?> { null }
"""

KEYBOARD = """package io.legado.app.ui.widget.components.mochi

import androidx.compose.foundation.focusable
import androidx.compose.ui.Modifier
import androidx.compose.ui.input.key.Key
import androidx.compose.ui.input.key.KeyEventType
import androidx.compose.ui.input.key.key
import androidx.compose.ui.input.key.onKeyEvent
import androidx.compose.ui.input.key.type

/** 键盘/遥控器上把 Enter、空格、方向键中心当作点击。 */
internal fun Modifier.keyboardClick(enabled: Boolean, onClick: () -> Unit): Modifier =
    onKeyEvent { event ->
        if (!enabled || (event.key != Key.Enter && event.key != Key.NumPadEnter &&
                event.key != Key.Spacebar && event.key != Key.DirectionCenter)) {
            false
        } else {
            if (event.type == KeyEventType.KeyUp) onClick()
            true
        }
    }.focusable(enabled)
"""

FILES = {
    "ui/widget/components/coui/CouiPageBackdrop.kt": BACKDROP,
    "ui/widget/components/mochi/KeyboardClick.kt": KEYBOARD,
}


def main() -> int:
    written = []
    for rel, content in FILES.items():
        path = os.path.join(ROOT, rel)
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                if f.read() == content:
                    continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        written.append(rel)
    if not written:
        print("PRUNE_SAME 9l1-repair: 两个声明已在位")
        return 0
    print(f"PRUNE_REPAIR 9l1: 补回 {len(written)} 个文件")
    for r in written:
        print(f"  {r}")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "repair(batch9l1): 补回 LocalCouiPageBackdrop 与 keyboardClick"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
