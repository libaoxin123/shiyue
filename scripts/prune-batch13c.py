#!/usr/bin/env python3
"""批次 13c（9l6f）：SettingItem / SelectionBottomBar 去 COUI 化，并删设置项 usePagerTopBar。"""
from prune13_common import *

# ---------------------------------------------------------------- 4) SettingItem
def do_setting_item(warn):
    p = C + "/settingItem/SettingItem.kt"
    rel = os.path.relpath(p, APP)
    src = read(p)
    src = drop(src, [
        ["import com.itos.coui.effect.couiButtonFeedback"],
        ["import com.itos.coui.layout.CouiPageDefaults"],
        ["import com.itos.coui.layout.Item as CouiItem"],
        ["import com.itos.coui.text.CouiTextKind"],
        ["import com.itos.coui.text.rememberCouiTextStyle"],
        ["import ui.feice.mochi.list.mochiListDivider"],
        ["val isCoui = false"],
        ["val couiColors = if (isCoui) CouiPageDefaults.themeColors() else null"],
        ["val trailingOption = option.takeIf { isCoui && trailingContent == null && !isExpandable }"],
        ["val interactionSource = if (isCoui && hasAction) remember { MutableInteractionSource() } else null"],
        [
            ".then(if (interactionSource != null) {",
            "Modifier.couiButtonFeedback(interactionSource = interactionSource, enabled = enabled, list = true)",
            "} else Modifier)",
        ],
        ["interactionSource = interactionSource,"],
    ], rel, warn)

    src = replace_block(
        src,
        ["val supporting: (@Composable () -> Unit)? = if (description != null || option != null && trailingOption == null) {"],
        ["    val supporting: (@Composable () -> Unit)? = if (description != null || option != null) {"],
        rel,
        warn,
    )
    src = replace_block(
        src,
        ["if (option != null && trailingOption == null) {"],
        ["                if (option != null) {"],
        rel,
        warn,
    )
    src = replace_block(
        src,
        [".semantics(mergeDescendants = !isCoui || hasAction) {"],
        ["        .semantics(mergeDescendants = true) {"],
        rel,
        warn,
    )
    src = replace_block(
        src,
        [".then(if (interactive && (!isCoui || hasAction)) {"],
        ["        .then(if (interactive) {"],
        rel,
        warn,
    )
    src = replace_block(
        src,
        ["indication = if (isCoui) null else LocalIndication.current,"],
        ["                indication = LocalIndication.current,"],
        rel,
        warn,
    )
    src = replace_block(
        src,
        [
            "onLongClick = if (!isCoui || hasChoiceMenu || onLongClick != null) {",
            "{",
            "if (hasChoiceMenu) showMenu = true",
            "onLongClick?.invoke()",
            "}",
            "} else null,",
        ],
        [
            "                onLongClick = {",
            "                    if (hasChoiceMenu) showMenu = true",
            "                    onLongClick?.invoke()",
            "                },",
        ],
        rel,
        warn,
    )
    src = replace_block(
        src,
        [
            "val tint = if (couiColors != null) {",
            "if (enabled) couiColors.summary else couiColors.disabled",
            "} else LegadoTheme.colorScheme.onSurfaceVariant",
        ],
        ["            val tint = LegadoTheme.colorScheme.onSurfaceVariant"],
        rel,
        warn,
    )
    src = replace_block(
        src,
        [
            "AppText(",
            "it,",
            "style = if (isCoui) rememberCouiTextStyle(CouiTextKind.ItemSummary)",
            "else LegadoTheme.typography.bodySmallEmphasized,",
            "fontFamily = if (isCoui) LegadoTheme.typography.bodySmallEmphasized.fontFamily else null,",
            "color = if (couiColors != null) {",
            "if (enabled) couiColors.summary else couiColors.disabled",
            "} else LegadoTheme.colorScheme.onSurface.copy(alpha = 0.7f),",
            ")",
        ],
        [
            "                    AppText(",
            "                        it,",
            "                        style = LegadoTheme.typography.bodySmallEmphasized,",
            "                        color = LegadoTheme.colorScheme.onSurface.copy(alpha = 0.7f),",
            "                    )",
        ],
        rel,
        warn,
    )
    src = replace_block(
        src,
        [
            "} else if (trailingOption != null && couiColors != null) {",
            "AppText(",
            "text = trailingOption,",
            "modifier = Modifier.widthIn(max = 162.dp),",
            "style = rememberCouiTextStyle(CouiTextKind.ItemValue),",
            "fontFamily = LegadoTheme.typography.labelMediumEmphasized.fontFamily,",
            "color = if (enabled) couiColors.summary else couiColors.disabled,",
            "maxLines = 2,",
            "overflow = TextOverflow.Ellipsis,",
            ")",
            "} else {",
        ],
        ["            } else {"],
        rel,
        warn,
    )
    src = replace_block(
        src,
        [
            "style = if (isCoui) rememberCouiTextStyle(CouiTextKind.ItemTitle)",
            "else LegadoTheme.typography.titleMedium,",
            "fontFamily = if (isCoui) LegadoTheme.typography.titleMedium.fontFamily else null,",
            "color = if (couiColors != null) {",
            "if (enabled) couiColors.title else couiColors.disabled",
            "} else Color.Unspecified,",
        ],
        [
            "            style = LegadoTheme.typography.titleMedium,",
            "            color = Color.Unspecified,",
        ],
        rel,
        warn,
    )

    # Column 里的 if (isCoui) { CouiItem(...) } else { ListItem(...) }
    src, _ = brace_if(
        src,
        "if (isCoui) {",
        mode="else_stmt",
        contains="CouiItem(",
        warn=warn,
        tag="SettingItem CouiItem",
    )
    write(p, src)


# ---------------------------------------------------------------- 5) SelectionBottomBar
def do_selection_bar(warn):
    p = C + "/SelectionBottomBar.kt"
    rel = os.path.relpath(p, APP)
    src = read(p)
    src = drop(src, [
        ["import com.itos.coui.floatingtoolbar.FloatingToolbar"],
        ["import com.itos.coui.floatingtoolbar.FloatingToolbarItem"],
    ], rel, warn)
    write(p, src)


# ---------------------------------------------------------------- 6) 设置项 usePagerTopBar
SETTING_DROPS = {
    APP + "/constant/PreferKey.kt": [
        ['const val usePagerTopBar = "usePagerTopBar"'],
    ],
    APP + "/data/repository/FeatureSettingsRepositories.kt": [
        ["usePagerTopBar = compatDsBoolean(PreferKey.usePagerTopBar) ?: false,"],
        ["PreferKey.usePagerTopBar to usePagerTopBar,"],
    ],
    APP + "/data/repository/ThemePackageSettingsRepository.kt": [
        ["usePagerTopBar = boolean(PreferKey.usePagerTopBar, false),"],
        ["PreferKey.usePagerTopBar to data.usePagerTopBar,"],
    ],
    APP + "/domain/model/settings/AppShellSettings.kt": [
        ["val usePagerTopBar: Boolean = false,"],
    ],
    APP + "/domain/model/settings/ThemeExportData.kt": [
        ["val usePagerTopBar: Boolean = false,"],
    ],
    APP + "/help/storage/BackupConfig.kt": [
        ["PreferKey.usePagerTopBar,"],
    ],
    APP + "/ui/config/themeConfig/ThemeConfigContract.kt": [
        ["data class SetUsePagerTopBar(val enabled: Boolean) : ThemeConfigIntent"],
    ],
    APP + "/ui/config/themeConfig/ThemeConfigViewModel.kt": [
        [
            "is ThemeConfigIntent.SetUsePagerTopBar -> updateAppShell {",
            "it.copy(usePagerTopBar = intent.enabled)",
            "}",
        ],
    ],
    APP + "/ui/main/MainContract.kt": [
        ["val usePagerTopBar: Boolean = false,"],
    ],
    APP + "/ui/main/MainViewModel.kt": [
        ["usePagerTopBar = appShell.usePagerTopBar,"],
    ],
    APP + "/feature/settings/search/SettingsSearchCatalog.kt": [
        ['SettingsSearchItem("theme.use_pager_top_bar", SettingsSearchPage.Theme, R.string.use_pager_top_bar, groupIndex = 3, groupTitleRes = R.string.main_navigation_settings, descriptionRes = R.string.use_pager_top_bar_summary, parentId = "theme.compose_engine"),'],
    ],
}

SETTING_REPLACES = {
    APP + "/feature/settings/search/SettingsSearchCatalog.kt": [
        ('parentId = "theme.use_pager_top_bar"', 'parentId = "theme.compose_engine"'),
    ],
}


def do_settings(warn):
    for p, groups in SETTING_DROPS.items():
        src = read(p)
        rel = os.path.relpath(p, APP)
        src = drop(src, groups, rel, warn)
        for old, new in SETTING_REPLACES.get(p, []):
            if old not in src:
                warn.append(rel + " 未找到替换点：" + old)
            src = src.replace(old, new)
        write(p, src)

def run():
    warn = []
    do_setting_item(warn)
    do_selection_bar(warn)
    do_settings(warn)
    left = []
    for root, _, files in os.walk(APP):
        for name in files:
            if not name.endswith(".kt"):
                continue
            p = os.path.join(root, name)
            body = read(p)
            if "pagerTopBarHost" in body or "LocalMainPagerTopBarHost" in body:
                left.append(os.path.relpath(p, APP) + " (pagerTopBarHost)")
            if "usePagerTopBar" in body:
                left.append(os.path.relpath(p, APP) + " (usePagerTopBar)")
            for pre in ("import io.oxygenx", "import com.itos.coui", "import ui.feice.mochi"):
                if body.startswith(pre) or (NL + pre) in body:
                    left.append(os.path.relpath(p, APP) + " (engine import)")
                    break
    print("PRUNE_13: 残留 " + ("无" if not left else ", ".join(left)))
    for w in warn:
        print("PRUNE_WARN 13: " + w)
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch13c/9l6f): SettingItem 与设置项去 COUI"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(run())
