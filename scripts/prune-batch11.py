#!/usr/bin/env python3
"""批次 11：顶栏固定，永不展开。

录屏里三个主页面顶部三种样子、并且随滚动先动，根因是 `GlassMediumFlexibleTopAppBar`
走的是 M3 Expressive 的 `MediumFlexibleTopAppBar`：展开 112dp（图标一行、大标题一行、
有副标题再来一行），滚动时按 `exitUntilCollapsedScrollBehavior` 折收成 64dp。
副标题有无让三页高度各不相同；折收让顶栏先于内容移动。

本批次把它钉成固定单行：

- `GlassMediumFlexibleTopAppBar` 只保留 pinned `TopAppBar`（64dp），副标题从
  「第二行」降级为「标题后紧跟的小号灰字」，同一行，高度恒定；
- `GlassTopAppBarDefaults.defaultScrollBehavior()` 恒为 `pinnedScrollBehavior()`，
  不再按主题开关返回 exitUntilCollapsed；
- 删掉设置项 `useFlexibleTopAppBar`（主题设置「使用弹性顶栏」，默认 true）及其
  PreferKey / ThemeSettings 字段 / 主题包与备份的读写 / 主题编辑面板的开关行。

48 处调用的参数表保持不变（`scrollBehavior` 仍接收，但 pinned 行为下 collapsedFraction
恒为 0），因此所有页面一起变成固定顶栏，无需改调用点。
"""
import os
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
BAR = APP + "/ui/widget/components/topbar/GlassMediumFlexibleTopAppBar.kt"

NEW_BAR = '''package io.legado.app.ui.widget.components.topbar

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.TopAppBarColors
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import io.legado.app.ui.theme.LocalAppUiConfiguration
import io.legado.app.ui.theme.LocalHazeState
import io.legado.app.ui.theme.responsiveHazeEffect
import io.legado.app.ui.widget.components.GlassDefaults
import io.legado.app.ui.widget.components.text.AdaptiveAnimatedText

/**
 * 全应用统一顶栏：固定单行（64dp），永不展开、不随滚动折收。
 *
 * 之前的实现走 M3 Expressive 的 `MediumFlexibleTopAppBar`：展开态 112dp，标题在图标行
 * 下方，有副标题时再占一行；滚动时按 exitUntilCollapsed 折收成 64dp。后果是顶栏先于
 * 内容移动，且书架（副标题多空）、发现（副标题是书源名）、我的（无副标题无动作）三个
 * 主页面高度各不相同。
 *
 * 现在统一成 pinned 单行：副标题降级为标题后面紧跟的小号灰字，同一行显示；页面切换
 * 时顶栏位置不动，只有标题与动作按页更换。
 */
@OptIn(ExperimentalMaterial3Api::class, ExperimentalLayoutApi::class)
@Composable
fun GlassMediumFlexibleTopAppBar(
    title: String,
    modifier: Modifier = Modifier,
    useCharMode: Boolean = false,
    subtitle: String? = null,
    scrollBehavior: GlassTopAppBarScrollBehavior? = null,
    navigationIcon: (@Composable () -> Unit)? = null,
    actions: @Composable RowScope.() -> Unit = {},
    isContentScrolled: Boolean? = null,
    compactMiuixActions: Boolean = false,
    bottomContent: @Composable (ColumnScope.() -> Unit)? = null
) {
    val hazeState = LocalHazeState.current
    val subtitleText = subtitle?.takeIf { it.isNotBlank() }
    val containerColor = GlassDefaults.secondaryColorOr { GlassTopAppBarDefaults.containerColor() }
    val background = modifier.background(color = containerColor)
    val finalModifier = hazeState?.let { background.responsiveHazeEffect(state = it) } ?: background

    Column(modifier = finalModifier) {
        TopAppBar(
            title = {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    AdaptiveAnimatedText(
                        text = title,
                        useCharMode = useCharMode,
                        modifier = Modifier.weight(1f, fill = false),
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis
                    )
                    if (subtitleText != null) {
                        Spacer(modifier = Modifier.width(8.dp))
                        Text(
                            text = subtitleText,
                            style = MaterialTheme.typography.labelMedium,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            maxLines = 1,
                            overflow = TextOverflow.Ellipsis,
                            modifier = Modifier.weight(1f)
                        )
                    }
                }
            },
            navigationIcon = navigationIcon ?: {},
            actions = {
                Box(modifier = Modifier.padding(end = 12.dp)) {
                    TopBarActionsRow { actions() }
                }
            },
            scrollBehavior = (scrollBehavior as? M3GlassScrollBehavior)?.m3Behavior,
            colors = TopAppBarDefaults.topAppBarColors(
                containerColor = Color.Transparent,
                scrolledContainerColor = Color.Transparent
            )
        )
        bottomContent?.invoke(this)
    }
}

object GlassTopAppBarDefaults {

    /**
     * 恒为 pinned：顶栏高度固定，内容滚动时只滚内容。
     *
     * 保留了 `GlassTopAppBarScrollBehavior` 这层包装，是为了 48 个调用点的参数表不变。
     */
    @OptIn(ExperimentalMaterial3Api::class)
    @Composable
    fun defaultScrollBehavior(): GlassTopAppBarScrollBehavior {
        val m3Behavior = TopAppBarDefaults.pinnedScrollBehavior()
        return remember(m3Behavior) { M3GlassScrollBehavior(m3Behavior) }
    }

    @Composable
    fun glassColors(): TopAppBarColors {

        val containerBaseColor = GlassDefaults.secondaryColorOr {
            MaterialTheme.colorScheme.surface
        }
        val containerColor = GlassDefaults.glassColor(
            noBlurColor = containerBaseColor,
            blurAlpha = GlassDefaults.TransparentAlpha
        )

        val scrolledBaseColor = GlassDefaults.secondaryColorOr {
            MaterialTheme.colorScheme.surfaceContainer
        }
        val scrolledContainerColor = if (LocalAppUiConfiguration.current.theme.enableBlur) {
            scrolledBaseColor.copy(alpha = GlassDefaults.TransparentAlpha)
        } else {
            scrolledBaseColor
        }

        return TopAppBarDefaults.topAppBarColors(
            containerColor = applyTopBarOpacity(containerColor),
            scrolledContainerColor = applyTopBarOpacity(scrolledContainerColor)
        )
    }

    @Composable
    fun containerColor(): Color {
        val baseColor = GlassDefaults.secondaryColorOr { MaterialTheme.colorScheme.surface }
        val glassColor = GlassDefaults.glassColor(
            noBlurColor = baseColor,
            blurAlpha = GlassDefaults.TransparentAlpha
        )
        return applyTopBarOpacity(glassColor)
    }

    @Composable
    fun scrolledContainerColor(): Color {
        val baseColor = GlassDefaults.secondaryColorOr {
            MaterialTheme.colorScheme.surfaceContainer
        }
        val glassColor = GlassDefaults.glassColor(
            noBlurColor = baseColor,
            blurAlpha = GlassDefaults.TransparentAlpha
        )
        return applyTopBarOpacity(glassColor)
    }

    @Composable
    fun controlContainerColor(): Color {
        val baseColor = GlassDefaults.glassColor(
            noBlurColor = MaterialTheme.colorScheme.surfaceContainerHighest,
            blurAlpha = GlassDefaults.DefaultBlurAlpha
        )
        return applyTopBarOpacity(baseColor)
    }

    @Composable
    private fun applyTopBarOpacity(color: Color): Color {
        val opacity = (LocalAppUiConfiguration.current.theme.topBarOpacity.coerceIn(0, 100)) / 100f
        return color.copy(alpha = (color.alpha * opacity).coerceIn(0f, 1f))
    }
}
'''

# 单行删除：文件 → 待删的那一行（连同行尾换行）
LINE_DROPS = [
    (APP + "/constant/PreferKey.kt",
     '    const val useFlexibleTopAppBar = "useFlexibleTopAppBar"\n'),
    (APP + "/domain/model/settings/ThemeSettings.kt",
     "    val useFlexibleTopAppBar: Boolean = true,\n"),
    (APP + "/domain/model/settings/ThemeExportData.kt",
     "    val useFlexibleTopAppBar: Boolean = true,\n"),
    (APP + "/data/repository/FeatureSettingsRepositories.kt",
     "    useFlexibleTopAppBar = compatDsBoolean(PreferKey.useFlexibleTopAppBar) ?: true,\n"),
    (APP + "/data/repository/FeatureSettingsRepositories.kt",
     "    PreferKey.useFlexibleTopAppBar to useFlexibleTopAppBar,\n"),
    (APP + "/data/repository/ThemePackageSettingsRepository.kt",
     "        useFlexibleTopAppBar = boolean(PreferKey.useFlexibleTopAppBar, true),\n"),
    (APP + "/data/repository/ThemePackageSettingsRepository.kt",
     "                PreferKey.useFlexibleTopAppBar to data.useFlexibleTopAppBar,\n"),
    (APP + "/help/config/ThemeImportExport.kt",
     '            useFlexibleTopAppBar = root.boolean("c0", true),\n'),
    (APP + "/help/storage/BackupConfig.kt",
     "        PreferKey.useFlexibleTopAppBar,\n"),
    (APP + "/core/ui/bookshelf/BookshelfHeader.kt",
     "    val flexibleTopBar = LocalAppUiConfiguration.current.theme.useFlexibleTopAppBar\n"),
    # 设置搜索目录里指向这个开关的入口一并撤掉
    (APP + "/feature/settings/search/SettingsSearchCatalog.kt",
     '        SettingsSearchItem("theme.use_flexible_top_bar", SettingsSearchPage.Theme, R.string.use_flexible_top_bar, groupIndex = 2, groupTitleRes = R.string.theme_top_bar_group, parentId = "theme.compose_engine"),\n'),
]

# 主题编辑面板里的开关行（含前置的 CompactSwitchSettingItem 调用）
THEME_SHEET = APP + "/ui/config/themeManage/EditThemeSheet.kt"
THEME_SHEET_BLOCK = """            CompactSwitchSettingItem(
                title = stringResource(R.string.use_flexible_top_bar),
                checked = data.useFlexibleTopAppBar,
                onCheckedChange = { data = data.copy(useFlexibleTopAppBar = it) }
            )
"""

# BookshelfHeader 的 remember key 里还要摘掉这个变量
SHELF_KEY_OLD = "key(density.density, density.fontScale, engine, flexibleTopBar)"
SHELF_KEY_NEW = "key(density.density, density.fontScale, engine)"


def main():
    warn = []
    bar = open(BAR, encoding="utf-8").read()
    before_bar = len(bar.splitlines())
    if "MediumFlexibleTopAppBar(" in bar:
        open(BAR, "w", encoding="utf-8").write(NEW_BAR)
        print(f"PRUNE_11: 顶栏 {before_bar} -> {len(NEW_BAR.splitlines())} 行（去掉弹性分支）")
    else:
        print("PRUNE_SAME 11: 顶栏已是固定单行")

    for path, line in LINE_DROPS:
        text = open(path, encoding="utf-8").read()
        if line not in text:
            if "useFlexibleTopAppBar" in text:
                warn.append(f"{path} 未找到待删行：{line.strip()}")
            continue
        open(path, "w", encoding="utf-8").write(text.replace(line, "", 1))

    sheet = open(THEME_SHEET, encoding="utf-8").read()
    if THEME_SHEET_BLOCK in sheet:
        open(THEME_SHEET, "w", encoding="utf-8").write(sheet.replace(THEME_SHEET_BLOCK, "", 1))
    elif "useFlexibleTopAppBar" in sheet:
        warn.append("EditThemeSheet 未找到弹性顶栏开关块")

    shelf = APP + "/core/ui/bookshelf/BookshelfHeader.kt"
    text = open(shelf, encoding="utf-8").read()
    if SHELF_KEY_OLD in text:
        open(shelf, "w", encoding="utf-8").write(text.replace(SHELF_KEY_OLD, SHELF_KEY_NEW, 1))

    # 收尾核验：全仓不应再出现该开关
    left = []
    for root, _, files in os.walk(APP):
        for name in files:
            if not name.endswith(".kt"):
                continue
            p = os.path.join(root, name)
            body = open(p, encoding="utf-8").read()
            if "useFlexibleTopAppBar" in body:
                left.append(p)
    if left:
        warn.append("仍有引用：" + ", ".join(sorted(left)))

    for w in warn:
        print(f"PRUNE_WARN 11: {w}")
    print("PRUNE_11: 顶栏固定单行（pinned 64dp），删 useFlexibleTopAppBar 设置项")

    subprocess.run(["git", "add", "-A"])
    # 幂等重跑时没有改动，commit 会失败，交给链脚本按「工作树干净」跳过
    subprocess.run(
        ["git", "commit", "-m", "prune(batch11): 顶栏固定单行，删弹性顶栏开关"]
    )
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
