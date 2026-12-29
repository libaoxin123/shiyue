#!/usr/bin/env python3
"""批次 9l6b：删掉四个零引用的引擎外观文件。

`isMiuixHyperOs4Enabled()` 恒为 false 之后，这几处组件只剩入口判定：
- `MiuixNativeTopBar` 首句就是 `if (!isMiuixHyperOs4Enabled()) { defaultBar(); return }`，
  玻璃实现整段不可达，而它本身已无调用方。
- `AppCouiTopBar` 的宿主只被 9l6a 删掉的 `AppCouiTabRow` 使用，现在零引用。
- `MochiBackdropRegistry` / `MochiScrollBlurProgress` 在 9l3/9l4e 摘掉宿主后只剩自引用。

顺带把 `TopBarOverflowMenu` 的玻璃锚点分支摘掉：唯一提供者 `LocalMiuixGlassTopBar`
就在被删的 `MiuixNativeTopBar` 里，锚点恒为 null。
"""
import os
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
OVERFLOW = APP + "/ui/widget/components/topbar/TopBarOverflowMenu.kt"
SELECTION_BAR = APP + "/ui/widget/components/SelectionBottomBar.kt"

DEAD_FILES = (
    APP + "/ui/widget/components/topbar/MiuixNativeTopBar.kt",
    APP + "/ui/widget/components/coui/AppCouiTopBar.kt",
    APP + "/ui/theme/MochiBackdropRegistry.kt",
    APP + "/ui/theme/MochiScrollBlurLocal.kt",
)

NEW_OVERFLOW = '''package io.legado.app.ui.widget.components.topbar

import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.runtime.Composable
import androidx.compose.ui.res.stringResource
import io.legado.app.R
import io.legado.app.ui.widget.components.icon.AppIcon
import io.legado.app.ui.widget.components.icon.AppIcons
import io.legado.app.ui.widget.components.menu.AppActionGroup
import io.legado.app.ui.widget.components.menu.AppActionMenu
import io.legado.app.ui.widget.components.menu.AppAnchoredPanel
import kotlinx.collections.immutable.ImmutableList

@Composable
internal fun TopBarOverflowMenu(
    expanded: Boolean,
    onExpandedChange: (Boolean) -> Unit,
    content: @Composable ColumnScope.(dismiss: () -> Unit) -> Unit,
) {
    // 弹层统一由 AppAnchoredPanel 分派；externalTrigger 让顶栏按钮自己维护开合。
    AppAnchoredPanel(
        expanded = expanded,
        onExpandedChange = onExpandedChange,
        externalTrigger = true,
        trigger = {
            TopBarActionButton(
                onClick = { open() },
                imageVector = AppIcons.MoreVert,
                contentDescription = stringResource(R.string.more_menu),
                modifier = this.modifier,
            )
        },
        content = content,
    )
}

/**
 * 声明式顶栏溢出菜单：整组条目与按钮一起交给 [AppActionMenu]。
 *
 * 只用于「静态命令 + 分段线」这类可声明的菜单；含搜索框、伪子菜单、动态长列表或需要
 * 自绘行的复杂面板仍走 [TopBarOverflowMenu] 的 content 路径。
 */
@Composable
internal fun TopBarActionMenu(
    groups: ImmutableList<AppActionGroup>,
    onAction: (String) -> Unit,
) {
    AppActionMenu(groups = groups, onAction = onAction) {
        AppIcon(
            imageVector = AppIcons.MoreVert,
            contentDescription = stringResource(R.string.more_menu),
            modifier = this.modifier,
        )
    }
}
'''

KDOC_OLD = """ * 多选栏的「更多」菜单：保持 `ActionItem` 的 `onClick` API 不变，在组件内部按 index
 * 映射成稳定 ID 的 `AppAction`，交给四引擎原生入口渲染；调用方零改动。
 *
 * [trigger] 只负责画外观，可点节点由 `AppActionMenu(Row)` 统一提供；默认实现是 M3 medium 档
 * 图标按钮，COUI 分支传入胶囊操作栏里的那格图标。
 *
 * `AppMenuAnchor.Row` 是刻意的：Miuix 的玻璃 morph 只有 `MiuixRowActions` 走
 * `isMiuixGlassMenuAvailable()` + `MiuixGlassMenuHost` 才拿得到；Icon 锚点的玻璃门禁
 * 依赖 `LocalMiuixGlassTopBar`，在底栏处默认为 false。
"""

KDOC_NEW = """ * 多选栏的「更多」菜单：保持 `ActionItem` 的 `onClick` API 不变，在组件内部按 index
 * 映射成稳定 ID 的 `AppAction`，交给 `AppActionMenu` 渲染；调用方零改动。
 *
 * [trigger] 只负责画外观，可点节点由 `AppActionMenu(Row)` 统一提供；默认实现是 M3 medium 档
 * 图标按钮。
"""


def main():
    if not any(os.path.exists(p) for p in DEAD_FILES):
        print("PRUNE_SAME 9l6b: 引擎外观文件已删除")
        return 0

    before = open(OVERFLOW, encoding="utf-8").read()
    if "GlassMenuAnchor" in before:
        open(OVERFLOW, "w", encoding="utf-8").write(NEW_OVERFLOW)
    else:
        print("PRUNE_WARN 9l6b: TopBarOverflowMenu 已无玻璃锚点，跳过重写")

    removed = []
    for path in DEAD_FILES:
        if os.path.exists(path):
            os.remove(path)
            removed.append(os.path.basename(path))

    bar = open(SELECTION_BAR, encoding="utf-8").read()
    if KDOC_OLD in bar:
        open(SELECTION_BAR, "w", encoding="utf-8").write(bar.replace(KDOC_OLD, KDOC_NEW, 1))
    else:
        print("PRUNE_WARN 9l6b: SelectionBottomBar 未找到玻璃门禁注释段")

    for path in (OVERFLOW,):
        body = open(path, encoding="utf-8").read()
        for key in ("Glass", "glass", "Miuix", "miuix", "Coui", "coui", "Mochi", "mochi", "top.yukonga"):
            if key in body:
                print(f"PRUNE_WARN 9l6b: {os.path.basename(path)} 仍残留 {key}，跳过")
                return 1

    print(
        f"PRUNE_9L6B: TopBarOverflowMenu {len(before.splitlines())} -> {len(NEW_OVERFLOW.splitlines())} 行, "
        f"删 {'/'.join(removed)}"
    )
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l6b): 删除零引用的引擎外观文件"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
