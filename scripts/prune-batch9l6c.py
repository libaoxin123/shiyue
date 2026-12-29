#!/usr/bin/env python3
"""批次 9l6c：`isMiuixHyperOs4Enabled()` 落地为 false，摘掉顶栏模糊与弹层宿主。

这个开关自 9a 起就写成 `false && …`，但函数本体一直留着，导致 9 处调用点还在
「看起来像可切换」。本批次把它清干净：

- 5 处 `alwaysShowSearch = isMiuixHyperOs4Enabled()` → `false`，
  `DynamicTopAppBar` 的 `showSearchAction && …` → `false`；
- 书架 `showAlternateSearchInMenu` → `false`；
- `BookshelfSeriesComponents` 的玻璃图标按钮分支整段删除；
- `ListSettingItem` 的 tiny 死守卫块删除；
- `MiuixBarEffects.kt` 只留 `LocalMiuixBarBackdrop`（玻璃菜单还在用它，9l6d 收尾），
  `MiuixBlurredTopBar` / `miuixBottomBarBlur` / `miuixCapsuleGlass` /
  `LocalHasMiuixPopupHost` 全删——三者的调用点早已为零。
"""
import os
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
EFFECTS = APP + "/ui/theme/MiuixBarEffects.kt"

FLAG_IMPORT = "import io.legado.app.ui.theme.isMiuixHyperOs4Enabled\n"

# alwaysShowSearch 的 5 个调用点，写法完全一致
ALWAYS_SHOW_OLD = "    val alwaysShowSearch = isMiuixHyperOs4Enabled()\n"
ALWAYS_SHOW_NEW = "    val alwaysShowSearch = false\n"

DYNAMIC_OLD = "    val alwaysShowSearch = showSearchAction && isMiuixHyperOs4Enabled()\n"
DYNAMIC_NEW = "    val alwaysShowSearch = false\n"

SHELF_OLD = """    val showAlternateSearchInMenu = false ||
            isMiuixHyperOs4Enabled()
"""
SHELF_NEW = """    val showAlternateSearchInMenu = false
"""

SERIES_KDOC_OLD = """/**
 * 抽屉操作按钮。
 *
 * HyperOS 4（Miuix 引擎 + 该开关 + 系统模糊可用）下用库的玻璃图标按钮，
 * 与顶栏、标签页同一套外形；其余引擎沿用系列 Tonal 按钮。
 * 不加这个分支时，整页原生外观里会突兀地出现两颗 M3 药丸。
 *
 * 关键：这里必须传 `backdrop = null`。抽屉是 `LazyGrid` 里跨整行的 item，
 * 在 item 内部对 Scaffold 的 backdrop 做采样会让 RenderThread 的 RenderNode
 * 树自引用，`prepareTreeImpl` 无限递归到栈溢出（真机 SIGSEGV 直接闪退，实测复现）。
 * 传 null 后走库的静态外观：外形与 OS4 按钮一致，只是不含实时模糊。
 */
"""
SERIES_KDOC_NEW = """/**
 * 抽屉操作按钮：系列 Tonal 按钮，与抽屉里其它按钮同一套外形。
 */
"""

SERIES_BLOCK = """    if (isMiuixHyperOs4Enabled()) {
        GlassIconButton(
            onClick = onClick,
            modifier = modifier.semantics { role = Role.Button },
            backdrop = null,
            size = 40.dp,
        ) {
            AppIcon(
                imageVector = icon,
                contentDescription = contentDescription,
                modifier = Modifier.size(20.dp),
                tint = MiuixTheme.colorScheme.onSurface,
            )
        }
        return
    }
"""

LIST_ITEM_BLOCK = """    // window 级 Miuix 弹层没有 popup host，host-based preference 弹不出；tiny 系列自带
    // Miuix 的 WindowListPopup，与宿主弹层同属 window 级，不退回 M3。
    if (false && !LocalHasMiuixPopupHost.current) {
        TinyDropdownSettingItem(
            title = title,
            selectedValue = selectedValue,
            displayEntries = displayEntries,
            entryValues = entryValues,
            description = description,
            imageVector = imageVector,
            enabled = enabled,
            unavailableValues = unavailableValues,
            onUnavailableSelected = onUnavailableSelected,
            onValueChange = onValueChange,
        )
        return
    }
"""

NEW_EFFECTS = '''package io.legado.app.ui.theme

import androidx.compose.runtime.compositionLocalOf
import top.yukonga.miuix.kmp.blur.LayerBackdrop

/** 顶栏/底栏玻璃采样的 backdrop；当前只由玻璃菜单宿主读取。 */
internal val LocalMiuixBarBackdrop = compositionLocalOf<LayerBackdrop?> { null }
'''

TARGETS = (
    APP + "/ui/book/bookmark/AllBookmarkScreen.kt",
    APP + "/ui/book/readRecord/ReadRecordScreen.kt",
    APP + "/ui/book/readaloud/cast/BgmPoolScreen.kt",
    APP + "/ui/book/readaloud/cast/VoicePoolScreen.kt",
    APP + "/ui/book/toc/rule/preview/TxtTocRulePreviewScreen.kt",
    APP + "/ui/main/bookshelf/BookshelfScreen.kt",
    APP + "/ui/widget/components/topbar/DynamicTopAppBar.kt",
)

SERIES = APP + "/ui/main/bookshelf/BookshelfSeriesComponents.kt"
LIST_ITEM = APP + "/ui/widget/components/settingItem/ListSettingItem.kt"


def main():
    before_effects = open(EFFECTS, encoding="utf-8").read()
    if "MiuixBlurredTopBar" not in before_effects:
        print("PRUNE_SAME 9l6c: MiuixBarEffects 已收敛")
        return 0

    warn = []
    for path in TARGETS:
        text = open(path, encoding="utf-8").read()
        hits = 0
        if ALWAYS_SHOW_OLD in text:
            text = text.replace(ALWAYS_SHOW_OLD, ALWAYS_SHOW_NEW, 1)
            hits += 1
        if DYNAMIC_OLD in text:
            text = text.replace(DYNAMIC_OLD, DYNAMIC_NEW, 1)
            hits += 1
        if SHELF_OLD in text:
            text = text.replace(SHELF_OLD, SHELF_NEW, 1)
            hits += 1
        if hits:
            text = text.replace(FLAG_IMPORT, "")
            if "isMiuixHyperOs4Enabled" in text:
                print(f"PRUNE_WARN 9l6c: {path.rsplit('/', 1)[-1]} 仍有开关引用，跳过")
                return 1
            open(path, "w", encoding="utf-8").write(text)

    series_before = open(SERIES, encoding="utf-8").read()
    series = series_before
    if SERIES_BLOCK not in series:
        warn.append("BookshelfSeriesComponents 未找到玻璃按钮分支")
    else:
        series = series.replace(SERIES_BLOCK, "", 1)
        series = series.replace(SERIES_KDOC_OLD, SERIES_KDOC_NEW, 1)
        for line in (
            FLAG_IMPORT,
            "import top.yukonga.miuix.kmp.glass.GlassIconButton\n",
            "import top.yukonga.miuix.kmp.theme.MiuixTheme\n",
        ):
            series = series.replace(line, "")
        for key in ("GlassIconButton", "MiuixTheme", "isMiuixHyperOs4Enabled"):
            if key in series:
                print(f"PRUNE_WARN 9l6c: BookshelfSeriesComponents 仍残留 {key}，跳过")
                return 1
        if series.count("{") - series.count("}") != series_before.count("{") - series_before.count("}"):
            print("PRUNE_WARN 9l6c: BookshelfSeriesComponents 大括号增量不一致，跳过")
            return 1
        open(SERIES, "w", encoding="utf-8").write(series)

    item = open(LIST_ITEM, encoding="utf-8").read()
    if LIST_ITEM_BLOCK not in item:
        warn.append("ListSettingItem 未找到 tiny 死守卫块")
    else:
        item = item.replace(LIST_ITEM_BLOCK, "", 1)
        item = item.replace("import io.legado.app.ui.theme.LocalHasMiuixPopupHost\n", "")
        if "TinyDropdownSettingItem(" in item:
            warn.append("ListSettingItem 仍有 TinyDropdownSettingItem 调用，导入保留")
        open(LIST_ITEM, "w", encoding="utf-8").write(item)

    open(EFFECTS, "w", encoding="utf-8").write(NEW_EFFECTS)

    for w in warn:
        print(f"PRUNE_WARN 9l6c: {w}")
    print(
        f"PRUNE_9L6C: 摘 isMiuixHyperOs4Enabled 8 处, "
        f"MiuixBarEffects {len(before_effects.splitlines())} -> {len(NEW_EFFECTS.splitlines())} 行"
    )
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l6c): 落地超 OS4 开关为 false，删顶栏模糊实现"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
