#!/usr/bin/env python3
"""批次 9l6d：弹层族收尾——只剩 Material 3。

`RoundDropdownMenu` 里还剩四条不可达路径（oxygenx / Miuix 玻璃 / WindowListPopup / Mochi），
`AppAnchoredPanel` 与 `MiuixGlassMenuHost` 只为其中的玻璃路径服务。本批次：

- `RoundDropdownMenu` 重写为单一 `DropdownMenu` + `MaterialExpressiveTheme`，删
  `GlassMenuAnchor`、`isMiuixGlassMenuAvailable`、`mochiAnchorMaxWidth`、
  `glassAnchor`、`LocalUseWindowPopupForMochiMenu`；
- `AppAnchoredPanel` 摘掉 `glassAnchor` 参数与 Mochi 相关注释；
- 删除零引用文件 `MiuixGlassMenuHost.kt`、`MochiPopover.kt`、
  `MochiOverlayAccessibility.kt`、`MochiOverlayBackdrop.kt`（9l6b-repair 临时补的那个）；
- 删除 `MiuixBarEffects.kt`（最后一个读者是上面的玻璃菜单分支），`LocalMiuixBarBackdrop` 归零。
"""
import os
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
MENU_ITEM = APP + "/ui/widget/components/menuItem"
ROUND_MENU = MENU_ITEM + "/RoundDropdownMenu.kt"
ANCHORED = APP + "/ui/widget/components/menu/AppAnchoredPanel.kt"

DEAD_FILES = (
    MENU_ITEM + "/MiuixGlassMenuHost.kt",
    APP + "/ui/widget/components/mochi/MochiPopover.kt",
    APP + "/ui/widget/components/mochi/MochiOverlayAccessibility.kt",
    APP + "/ui/theme/MochiOverlayBackdrop.kt",
    APP + "/ui/theme/MiuixBarEffects.kt",
)

NEW_ROUND_MENU = '''package io.legado.app.ui.widget.components.menuItem

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.safeDrawing
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyListScope
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.MaterialExpressiveTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.MotionScheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.Typography
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.layout.IntrinsicMeasurable
import androidx.compose.ui.layout.IntrinsicMeasureScope
import androidx.compose.ui.layout.Layout
import androidx.compose.ui.layout.Measurable
import androidx.compose.ui.layout.MeasurePolicy
import androidx.compose.ui.layout.MeasureResult
import androidx.compose.ui.layout.MeasureScope
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.LocalWindowInfo
import androidx.compose.ui.unit.Constraints
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.constrainHeight
import androidx.compose.ui.unit.constrainWidth
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.isSpecified
import io.legado.app.ui.theme.LegadoTheme
import io.legado.app.ui.theme.ProvideAppDensity
import io.legado.app.ui.theme.rememberOpaqueColorScheme

/**
 * 圆角下拉菜单：Material 3 弹层，内容统一套一层 expressive 主题。
 *
 * 容器色固定 `surfaceContainerLow`，避免 Menu 默认 elevation 又叠一层灰底。
 */
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun RoundDropdownMenu(
    expanded: Boolean,
    onDismissRequest: () -> Unit,
    modifier: Modifier = Modifier,
    shape: Shape = defaultRoundDropdownShape(),
    shadowElevation: Dp = 4.dp,
    verticalSpacing: Dp = defaultRoundDropdownSpacing(),
    content: @Composable ColumnScope.(dismiss: () -> Unit) -> Unit
) {
    val colorScheme = rememberOpaqueColorScheme()
    val popupContainerColor = LegadoTheme.colorScheme.surfaceContainerLow

    DropdownMenu(
        expanded = expanded,
        onDismissRequest = onDismissRequest,
        modifier = modifier,
        shape = shape,
        shadowElevation = shadowElevation,
        containerColor = popupContainerColor
    ) {
        ProvideAppDensity {
            MaterialExpressiveTheme(
                colorScheme = colorScheme,
                typography = Typography(),
                motionScheme = MotionScheme.expressive(),
                shapes = Shapes()
            ) {
                Column(
                    verticalArrangement = Arrangement.spacedBy(verticalSpacing)
                ) {
                    content(onDismissRequest)
                }
            }
        }
    }
}

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun RoundDropdownMenuLazy(
    expanded: Boolean,
    onDismissRequest: () -> Unit,
    modifier: Modifier = Modifier,
    shape: Shape = defaultRoundDropdownShape(),
    shadowElevation: Dp = 4.dp,
    verticalSpacing: Dp = defaultRoundDropdownSpacing(),
    maxHeight: Dp = Dp.Unspecified,
    menuWidth: Dp = 280.dp,
    content: LazyListScope.(dismiss: () -> Unit) -> Unit
) {
    // Resolve against the host window before entering Popup's separate composition.
    // Like the group menu, allow a long list to use the available height instead of a fixed cap.
    val density = LocalDensity.current
    val windowHeight = LocalWindowInfo.current.containerSize.height
    val safeInsets = WindowInsets.safeDrawing
    val viewportHeight = if (maxHeight.isSpecified) maxHeight else with(density) {
        (windowHeight - safeInsets.getTop(this) - safeInsets.getBottom(this))
            .coerceAtLeast(0).toDp().minus(48.dp).coerceAtLeast(48.dp)
    }
    val colorScheme = rememberOpaqueColorScheme()
    val popupContainerColor = LegadoTheme.colorScheme.surfaceContainerLow

    DropdownMenu(
        expanded = expanded,
        onDismissRequest = onDismissRequest,
        modifier = modifier,
        shape = shape,
        shadowElevation = shadowElevation,
        containerColor = popupContainerColor
    ) {
        ProvideAppDensity {
            MaterialExpressiveTheme(
                colorScheme = colorScheme,
                typography = Typography(),
                motionScheme = MotionScheme.expressive(),
                shapes = Shapes()
            ) {
                LazyMenuViewport(menuWidth, viewportHeight) {
                    LazyColumn(verticalArrangement = Arrangement.spacedBy(verticalSpacing)) {
                        content(onDismissRequest)
                    }
                }
            }
        }
    }
}

@Composable
private fun defaultRoundDropdownShape(): Shape = MaterialTheme.shapes.medium

@Composable
private fun defaultRoundDropdownSpacing(): Dp = 8.dp

// Popup containers may query intrinsic sizes. Answer at the viewport boundary rather than
// forwarding those queries to LazyColumn's SubcomposeLayout. Actual height can still shrink
// for a short menu, and both dimensions remain constrained by the available window space.
//
// 注意：min/max intrinsic 高度都报 maxHeight 是有意的。LazyColumn 的 intrinsic 高度为 0，
// 若这里返回 0，父容器按 intrinsic 约束测量时菜单会变成 0 高度而不可见。代价是当父容器确实
// 用 intrinsic 决定高度时，短菜单会被撑到 maxHeight；走正常 measure 路径（见上面的 measure）
// 时仍会按内容收缩。修改前请同时更新 RoundDropdownMenuLazyTest 的 intrinsic 断言。
@Composable
internal fun LazyMenuViewport(width: Dp, maxHeight: Dp, content: @Composable () -> Unit) {
    val policy = remember(width, maxHeight) {
        object : MeasurePolicy {
            override fun MeasureScope.measure(
                measurables: List<Measurable>, constraints: Constraints,
            ): MeasureResult {
                val widthPx = constraints.constrainWidth(width.roundToPx())
                val heightPx = constraints.constrainHeight(maxHeight.roundToPx())
                val child = measurables.single().measure(
                    constraints.copy(
                        minWidth = widthPx,
                        maxWidth = widthPx,
                        minHeight = 0,
                        maxHeight = heightPx
                    )
                )
                return layout(
                    widthPx,
                    constraints.constrainHeight(child.height)
                ) { child.placeRelative(0, 0) }
            }

            override fun IntrinsicMeasureScope.minIntrinsicWidth(
                measurables: List<IntrinsicMeasurable>,
                height: Int
            ) = width.roundToPx()

            override fun IntrinsicMeasureScope.maxIntrinsicWidth(
                measurables: List<IntrinsicMeasurable>,
                height: Int
            ) = width.roundToPx()

            override fun IntrinsicMeasureScope.minIntrinsicHeight(
                measurables: List<IntrinsicMeasurable>,
                width: Int
            ) = maxHeight.roundToPx()

            override fun IntrinsicMeasureScope.maxIntrinsicHeight(
                measurables: List<IntrinsicMeasurable>,
                width: Int
            ) = maxHeight.roundToPx()
        }
    }
    Layout(content = content, measurePolicy = policy)
}
'''

NEW_ANCHORED = '''package io.legado.app.ui.widget.components.menu

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import io.legado.app.ui.widget.components.menuItem.RoundDropdownMenu

/**
 * 任意内容弹层的统一入口：带搜索框、复杂行或长列表的面板走这里。
 *
 * 触发器默认由组件渲染，[trigger] 为纯展示内容（见 [AppMenuTriggerScope]），
 * 由入口包装成唯一可点控件；面板容器固定为 [RoundDropdownMenu]（Material 3）。
 *
 * [externalTrigger] 是**兼容路径**：调用方自己渲染可点按钮（如顶栏的 `TopBarActionButton`），
 * 通过 [AppMenuTriggerScope.open] / [AppMenuTriggerScope.modifier] 接入，本入口只接管弹层分派。
 * 该路径不再包可点节点，因此 [trigger] 里的按钮必须自己调 [AppMenuTriggerScope.open]，
 * 且 [width] 不生效。
 */
@Composable
fun AppAnchoredPanel(
    expanded: Boolean,
    onExpandedChange: (Boolean) -> Unit,
    modifier: Modifier = Modifier,
    width: Dp = 280.dp,
    externalTrigger: Boolean = false,
    trigger: @Composable AppMenuTriggerScope.() -> Unit,
    content: @Composable ColumnScope.(dismiss: () -> Unit) -> Unit,
) {
    if (externalTrigger) {
        ExternalTriggerPanel(expanded, onExpandedChange, modifier, trigger, content)
        return
    }
    val scope = remember(onExpandedChange) {
        AppMenuTriggerScopeImpl(Modifier) { onExpandedChange(true) }
    }
    Box {
        Box(
            scope.modifier.clickable { onExpandedChange(true) },
        ) { scope.trigger() }
        RoundDropdownMenu(
            expanded = expanded,
            onDismissRequest = { onExpandedChange(false) },
            modifier = modifier,
            content = content,
        )
    }
}

/** 兼容路径：调用方按钮 + 统一弹层分派。 */
@Composable
private fun ExternalTriggerPanel(
    expanded: Boolean,
    onExpandedChange: (Boolean) -> Unit,
    modifier: Modifier,
    trigger: @Composable AppMenuTriggerScope.() -> Unit,
    content: @Composable ColumnScope.(dismiss: () -> Unit) -> Unit,
) {
    val scope = remember(onExpandedChange) {
        AppMenuTriggerScopeImpl(Modifier) { onExpandedChange(true) }
    }
    Box {
        scope.trigger()
        RoundDropdownMenu(
            expanded = expanded,
            onDismissRequest = { onExpandedChange(false) },
            modifier = modifier,
            content = content,
        )
    }
}
'''


def main():
    if not os.path.exists(ROUND_MENU) or "GlassMenuAnchor" not in open(ROUND_MENU, encoding="utf-8").read():
        print("PRUNE_SAME 9l6d: 弹层族已收敛")
        return 0

    before_round = open(ROUND_MENU, encoding="utf-8").read()
    open(ROUND_MENU, "w", encoding="utf-8").write(NEW_ROUND_MENU)

    before_anchored = open(ANCHORED, encoding="utf-8").read()
    open(ANCHORED, "w", encoding="utf-8").write(NEW_ANCHORED)

    removed = []
    for path in DEAD_FILES:
        if os.path.exists(path):
            os.remove(path)
            removed.append(os.path.basename(path))

    for path in (ROUND_MENU, ANCHORED):
        body = open(path, encoding="utf-8").read()
        for key in (
            "Glass", "Miuix", "miuix", "Coui", "coui", "Mochi", "mochi",
            "top.yukonga", "io.oxygenx", "ui.feice",
        ):
            if key in body:
                print(f"PRUNE_WARN 9l6d: {os.path.basename(path)} 仍残留 {key}，跳过")
                return 1

    print(
        f"PRUNE_9L6D: RoundDropdownMenu {len(before_round.splitlines())} -> "
        f"{len(NEW_ROUND_MENU.splitlines())} 行, AppAnchoredPanel "
        f"{len(before_anchored.splitlines())} -> {len(NEW_ANCHORED.splitlines())} 行, "
        f"删 {'/'.join(removed)}"
    )
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l6d): 弹层族收敛到 Material 3"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
