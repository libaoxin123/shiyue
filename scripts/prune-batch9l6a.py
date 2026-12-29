#!/usr/bin/env python3
"""批次 9l6a：tabRow 族收敛到 Material 3。

`isMiuixHyperOs4Enabled()` 自 9a 起恒为 false，`ThemeResolver.isCouiSupported()` 的调用点
也都写成 `if (false && …)`，所以 AppTabRow 里的 Glass 标签行、CardTabRow 里的
`GlassSegmentedTabRow` / `AppCouiTabRow` / `MochiSegmentedControl` 三条分支全部不可达，
`AppCouiTabRow.kt` 也随之成为零引用文件。

替换逻辑：
- `AppTabRow` 直接按 Material 的间距规则写死（尾端内缩 16dp），删掉 `AppGlassTabRow`
  与只为它服务的 `computeGlassTabSamplingRange`。
- `CardTabRow` 保留 `NormalCard` 卡片式标签，圆角固定 12dp。
- `AppTabRowIconButton` 只留 Material 的 `SmallOutlinedButton` / `SmallToggleButton`，
  删掉 COUI 的 `CouiTabIconButton` 与那行多余的 `Unit`。
"""
import os
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
TAB = APP + "/ui/widget/components/tabRow"
APP_TAB_ROW = TAB + "/AppTabRow.kt"
CARD_TAB_ROW = TAB + "/CardTabRow.kt"
TAB_ICON_BUTTON = TAB + "/AppTabRowIconButton.kt"
APP_COUI_TAB_ROW = TAB + "/AppCouiTabRow.kt"

NEW_APP_TAB_ROW = '''package io.legado.app.ui.widget.components.tabRow

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.material3.PrimaryScrollableTabRow
import androidx.compose.material3.PrimaryTabRow
import androidx.compose.material3.Tab
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import io.legado.app.ui.theme.LegadoTheme
import io.legado.app.ui.theme.fadingEdge
import io.legado.app.ui.widget.components.text.AppText

/**
 * Material 3 标签栏。
 *
 * 右侧带动作按钮时，标签行尾固定内缩 16dp，让指示器与按钮的水平内边距对齐；
 * 没有按钮时不吃任何内边距，由调用方用 [horizontalPadding] 自己决定。
 */
@Suppress("UNUSED_PARAMETER")
@Composable
fun AppTabRow(
    tabTitles: List<String>,
    selectedTabIndex: Int,
    onTabSelected: (Int) -> Unit,
    modifier: Modifier = Modifier,
    isScrollable: Boolean = true,
    horizontalPadding: Dp = 0.dp,
    trailingAction: (@Composable () -> Unit)? = null,
) {
    val rowModifier = if (trailingAction == null) modifier else modifier.padding(end = 16.dp)
    if (trailingAction == null) {
        AppTabRowContent(tabTitles, selectedTabIndex, onTabSelected, rowModifier, isScrollable)
    } else {
        Row(
            modifier = rowModifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.spacedBy(8.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            AppTabRowContent(
                tabTitles = tabTitles,
                selectedTabIndex = selectedTabIndex,
                onTabSelected = onTabSelected,
                modifier = Modifier.weight(1f),
                isScrollable = isScrollable,
            )
            Box { trailingAction() }
        }
    }
}

@Composable
private fun AppTabRowContent(
    tabTitles: List<String>,
    selectedTabIndex: Int,
    onTabSelected: (Int) -> Unit,
    modifier: Modifier,
    isScrollable: Boolean,
) {
    if (tabTitles.isEmpty()) return
    if (isScrollable) {
        val scrollState = rememberScrollState()
        PrimaryScrollableTabRow(
            selectedTabIndex = selectedTabIndex,
            scrollState = scrollState,
            edgePadding = 0.dp,
            divider = { },
            containerColor = Color.Transparent,
            minTabWidth = 0.dp,
            modifier = modifier.fadingEdge(scrollState, gradientWidth = 16.dp)
        ) {
            tabTitles.forEachIndexed { index, title ->
                AppTab(
                    selected = selectedTabIndex == index,
                    onClick = { onTabSelected(index) },
                    title = title
                )
            }
        }
    } else {
        PrimaryTabRow(
            selectedTabIndex = selectedTabIndex,
            divider = { },
            containerColor = Color.Transparent,
            modifier = modifier
        ) {
            tabTitles.forEachIndexed { index, title ->
                AppTab(
                    selected = selectedTabIndex == index,
                    onClick = { onTabSelected(index) },
                    title = title
                )
            }
        }
    }
}

@Composable
private fun AppTab(
    selected: Boolean,
    onClick: () -> Unit,
    title: String
) {
    Tab(
        selected = selected,
        onClick = onClick,
        text = {
            AppText(
                text = title,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
                style = LegadoTheme.typography.labelLargeEmphasized,
                modifier = Modifier.padding(horizontal = 8.dp),
                color = if (selected) LegadoTheme.colorScheme.primary else LegadoTheme.colorScheme.onSurfaceVariant
            )
        }
    )
}
'''

NEW_CARD_TAB_ROW_HEAD = '''package io.legado.app.ui.widget.components.tabRow

import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.snap
import androidx.compose.animation.core.tween
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.SideEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.onSizeChanged
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.role
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import io.legado.app.ui.theme.LegadoTheme
import io.legado.app.ui.widget.components.card.NormalCard
import io.legado.app.ui.widget.components.text.AppText

@Composable
fun CardTabRow(
    tabTitles: List<String>,
    selectedTabIndex: Int,
    onTabSelected: (Int) -> Unit,
    onTabLongClick: ((Int) -> Unit)? = null,
    modifier: Modifier = Modifier,
    tabEndContent: (@Composable (Int) -> Unit)? = null,
    scrollable: Boolean = false,
) {'''

NEW_TAB_ICON_BUTTON = '''package io.legado.app.ui.widget.components.tabRow

import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import io.legado.app.ui.widget.components.button.series.SmallOutlinedButton
import io.legado.app.ui.widget.components.button.series.SmallToggleButton

@Composable
fun AppTabRowIconButton(
    icon: ImageVector,
    contentDescription: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    checked: Boolean? = null,
) {
    val buttonModifier = modifier.semantics {
        if (checked != null) selected = checked
    }
    if (checked == null) {
        SmallOutlinedButton(onClick, buttonModifier, icon = icon, contentDescription = contentDescription)
    } else {
        SmallToggleButton(checked, { onClick() }, buttonModifier, icon = icon, contentDescription = contentDescription)
    }
}
'''

USE_MOCHI_MODIFIER = '''                    .then(
                        if (useMochi) Modifier.mochiPressDeform(scale = 0.98f, follow = 0.dp)
                        else Modifier
                    )
'''

CORNER_RADIUS_MOCHI = "                cornerRadius = if (useMochi) 50.dp else 12.dp\n"
CORNER_RADIUS_M3 = "                cornerRadius = 12.dp\n"


def main():
    if not os.path.exists(APP_COUI_TAB_ROW) and os.path.exists(APP_TAB_ROW) \
            and "AppGlassTabRow" not in open(APP_TAB_ROW, encoding="utf-8").read():
        print("PRUNE_SAME 9l6a: tabRow 族已收敛")
        return 0

    warn = []

    # 1. AppTabRow 整文件重写
    before_app = open(APP_TAB_ROW, encoding="utf-8").read()
    open(APP_TAB_ROW, "w", encoding="utf-8").write(NEW_APP_TAB_ROW)

    # 2. CardTabRow：换表头，删三段不可达分支与 mochi 装饰
    before_card = open(CARD_TAB_ROW, encoding="utf-8").read()
    text = before_card
    anchor = "\n    val scrollState = rememberScrollState()\n    val tabWidths = remember(tabTitles) { mutableStateMapOf<Int, Int>() }\n"
    idx = text.find(anchor)
    if idx < 0:
        print("PRUNE_WARN 9l6a: CardTabRow 未找到主体锚点，跳过")
        return 1
    text = NEW_CARD_TAB_ROW_HEAD + text[idx:]
    text = text.replace(USE_MOCHI_MODIFIER, "", 1)
    if CORNER_RADIUS_MOCHI in text:
        text = text.replace(CORNER_RADIUS_MOCHI, CORNER_RADIUS_M3, 1)
    else:
        warn.append("CardTabRow 未找到 cornerRadius=useMochi 表达式")
    if "useMochi" in text:
        print("PRUNE_WARN 9l6a: CardTabRow 仍残留 useMochi，跳过")
        return 1
    if text.count("{") - text.count("}") != before_card.count("{") - before_card.count("}"):
        print("PRUNE_WARN 9l6a: CardTabRow 大括号增量不一致，跳过")
        return 1
    open(CARD_TAB_ROW, "w", encoding="utf-8").write(text)

    # 3. AppTabRowIconButton 整文件重写
    before_btn = open(TAB_ICON_BUTTON, encoding="utf-8").read()
    open(TAB_ICON_BUTTON, "w", encoding="utf-8").write(NEW_TAB_ICON_BUTTON)

    # 4. 删除零引用的 AppCouiTabRow.kt
    os.remove(APP_COUI_TAB_ROW)

    for path in (APP_TAB_ROW, CARD_TAB_ROW, TAB_ICON_BUTTON):
        body = open(path, encoding="utf-8").read()
        for key in ("Glass", "Coui", "coui", "Mochi", "mochi", "top.yukonga", "ui.feice.mochi", "com.itos.coui"):
            if key in body:
                print(f"PRUNE_WARN 9l6a: {os.path.basename(path)} 仍残留 {key}，跳过")
                return 1

    for w in warn:
        print(f"PRUNE_WARN 9l6a: {w}")
    print(
        f"PRUNE_9L6A: AppTabRow {len(before_app.splitlines())} -> {len(NEW_APP_TAB_ROW.splitlines())} 行, "
        f"CardTabRow {len(before_card.splitlines())} -> {len(text.splitlines())} 行, "
        f"AppTabRowIconButton {len(before_btn.splitlines())} -> {len(NEW_TAB_ICON_BUTTON.splitlines())} 行, "
        f"删 AppCouiTabRow.kt"
    )
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l6a): tabRow 族收敛到 Material 3"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
