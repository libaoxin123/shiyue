package io.legado.app.ui.config.themeConfig

import io.legado.app.feature.settings.search.SearchableSetting
import io.legado.app.feature.settings.search.SearchableSettingsList
import android.annotation.SuppressLint
import android.content.Context
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.animateDpAsState
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.ExperimentalFoundationApi
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.BrightnessMedium
import androidx.compose.material.icons.filled.Check
import androidx.compose.material.icons.filled.DarkMode
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.LightMode
import androidx.compose.material3.ButtonGroupDefaults
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.material3.ToggleButton
import androidx.compose.material3.ToggleButtonDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.input.nestedscroll.nestedScroll
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalResources
import androidx.compose.ui.res.stringArrayResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.role
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.constraintlayout.compose.ConstraintLayout
import io.legado.app.R
import io.legado.app.domain.model.settings.NavigationAnimationStyle
import io.legado.app.domain.model.settings.TextAnimationLevel
import io.legado.app.domain.model.settings.ThemeSettings
import io.legado.app.domain.model.settings.isEyeProtectionConfigured
import io.legado.app.ui.theme.ComposeEngine
import io.legado.app.ui.theme.LegadoTheme
import io.legado.app.ui.theme.ThemeEngine
import io.legado.app.ui.theme.ThemeResolver
import io.legado.app.ui.theme.adaptiveContentPadding
import io.legado.app.ui.widget.components.AppScaffold
import io.legado.app.ui.widget.components.FontFolderState
import io.legado.app.ui.widget.components.FontSelectSheet
import io.legado.app.ui.widget.components.SplicedColumnGroup
import io.legado.app.ui.widget.components.alert.AppAlertDialog
import io.legado.app.ui.widget.components.card.InfoCard
import io.legado.app.ui.widget.components.dialog.ColorPickerSheet
import io.legado.app.ui.widget.components.dialog.TimePickerDialog
import io.legado.app.ui.widget.components.icon.AppIcon
import io.legado.app.ui.widget.components.icon.AppIcons
import io.legado.app.ui.widget.components.modalBottomSheet.SheetAction
import io.legado.app.ui.widget.components.settingItem.ClickableSettingItem
import io.legado.app.ui.widget.components.settingItem.DropdownListSettingItem
import io.legado.app.ui.widget.components.settingItem.SliderSettingItem
import io.legado.app.ui.widget.components.settingItem.SwitchSettingItem
import io.legado.app.ui.widget.components.text.AppText
import io.legado.app.ui.widget.components.topbar.GlassMediumFlexibleTopAppBar
import io.legado.app.ui.widget.components.topbar.GlassTopAppBarDefaults
import io.legado.app.ui.widget.components.topbar.TopBarNavigationButton

@OptIn(ExperimentalMaterial3Api::class, ExperimentalFoundationApi::class)
@Composable
fun ThemeConfigScreen(
    state: ThemeConfigUiState,
    onIntent: (ThemeConfigIntent) -> Unit,
    onBackClick: () -> Unit,
    onNavigateToCustomTheme: () -> Unit,
    onNavigateToThemeManage: () -> Unit,
    useNavigationRail: Boolean = false,
) {
    val appShell = state.appShell
    val theme = state.theme
    val composeEngine = ThemeResolver.resolveComposeEngine(appShell.composeEngine)
    val scrollBehavior = GlassTopAppBarDefaults.defaultScrollBehavior()
    val context = LocalContext.current
    val resources = LocalResources.current
    fun updateTheme(transform: (ThemeSettings) -> ThemeSettings) =
        onIntent(ThemeConfigIntent.UpdateTheme(transform))
    val fontFolderState = remember(state.fontFolder) {
        FontFolderState.Loaded(state.fontFolder.takeIf { it.isNotEmpty() }?.let(android.net.Uri::parse))
    }

    AppScaffold(
        modifier = Modifier.nestedScroll(scrollBehavior.nestedScrollConnection),
        topBar = {
            GlassMediumFlexibleTopAppBar(
                title = stringResource(R.string.theme_setting),
                scrollBehavior = scrollBehavior,
                navigationIcon = {
                    TopBarNavigationButton(onClick = onBackClick)
                }
            )
        }
    ) { paddingValues ->
        SearchableSettingsList(
            modifier = Modifier.fillMaxSize(),
            contentPadding = adaptiveContentPadding(
                top = paddingValues.calculateTopPadding(),
                bottom = 120.dp
            )
        ) {
            item("theme-palette") {
                val isMiuixEngine = composeEngine == ComposeEngine.Miuix
                val isCouiEngine = composeEngine == ComposeEngine.Coui
                // Miuix / COUI / Oxygen 未启用自定义主题色时配色由引擎内置方案决定，
                // 不显示项目自绘色板预览卡，也不提供主题配色列表。
                val useBuiltInPaletteEngine = isMiuixEngine || isCouiEngine || composeEngine == ComposeEngine.Oxygen
                val isDarkTheme = LegadoTheme.isDark

                val themeItems = stringArrayResource(R.array.themes_item)
                val themeValues = stringArrayResource(R.array.themes_value)
                val themes = remember(themeItems, themeValues) {
                    themeItems.zip(themeValues).toList()
                }

                if (!useBuiltInPaletteEngine) {
                    Column(
                        horizontalAlignment = Alignment.CenterHorizontally,
                        modifier = Modifier.fillMaxWidth()
                    ) {
                        ThemeCard(
                            context = context,
                            value = theme.appTheme,
                            isDark = isDarkTheme,
                            isAmoled = theme.isPureBlack,
                            paletteStyle = theme.paletteStyle,
                            customLightSeedColor = theme.customPrimary,
                            customNightSeedColor = theme.customNightPrimary
                        )

                        if (composeEngine == ComposeEngine.Material) {
                            Spacer(modifier = Modifier.height(16.dp))
                            SearchableSetting("theme.theme_mode") {
                                ThemeModeSelector(
                                    selectedMode = appShell.themeMode,
                                    onModeSelected = { mode ->
                                        onIntent(ThemeConfigIntent.SetThemeMode(mode))
                                    }
                                )
                            }

                            Spacer(modifier = Modifier.height(16.dp))

                            SearchableSetting("theme.theme") {
                                ThemeColorSelector(
                                    context = context,
                                    themes = themes,
                                    selectedTheme = theme.appTheme,
                                    isDark = isDarkTheme,
                                    isAmoled = theme.isPureBlack,
                                    paletteStyle = theme.paletteStyle,
                                    customLightSeedColor = theme.customPrimary,
                                    customNightSeedColor = theme.customNightPrimary,
                                    onThemeSelected = {
                                        onIntent(ThemeConfigIntent.SelectTheme(it))
                                    }
                                )
                            }
                        }
                    }
                }

                Spacer(modifier = Modifier.height(16.dp))

                AnimatedVisibility(visible = theme.showRefactorTip) {
                    InfoCard(
                        text = stringResource(R.string.theme_refactor_tip),
                        modifier = Modifier.padding(bottom = 16.dp),
                        actionDescription = stringResource(R.string.close),
                        onAction = { onIntent(ThemeConfigIntent.DismissRefactorTip) }
                    )
                }

                SplicedColumnGroup {
                    if (isMiuixEngine) {
                    }
                    if (composeEngine != ComposeEngine.Material) {
                        SearchableSetting("theme.theme_mode") {
                            DropdownListSettingItem(
                                title = stringResource(R.string.theme_mode),
                                selectedValue = appShell.themeMode,
                                displayEntries = stringArrayResource(R.array.theme_mode),
                                entryValues = stringArrayResource(R.array.theme_mode_v),
                                onValueChange = { mode ->
                                    onIntent(
                                        ThemeConfigIntent.SetThemeMode(mode)
                                    )
                                }
                            )
                        }

                        // Miuix / COUI / Oxygen 都提供「自定义主题色」：关闭时配色由引擎内置方案决定。
                        if (useBuiltInPaletteEngine) {
                        }

                        // 未启用自定义主题色时内置配色引擎不提供主题选择；开启后走统一 14 项。
                        // 首项（appTheme == "0"）恒为「动态取色」：COUI 开启自定义主题色后
                        // 也真正走系统动态取色，不再替换成引擎内置预设的别名。
                        if (!useBuiltInPaletteEngine || theme.useMiuixMonet) {
                            SearchableSetting("theme.theme") {
                                DropdownListSettingItem(
                                    title = stringResource(R.string.theme),
                                    selectedValue = theme.appTheme,
                                    displayEntries = themes.map { it.first }.toTypedArray(),
                                    entryValues = themes.map { it.second }.toTypedArray(),
                                    onValueChange = { value ->
                                        onIntent(ThemeConfigIntent.SelectTheme(value))
                                    }
                                )
                            }
                        }
                    }
                    if (theme.appTheme == "12" && (!useBuiltInPaletteEngine || theme.useMiuixMonet)) {
                        SearchableSetting("theme.custom_theme_colors") {
                            ClickableSettingItem(
                                title = stringResource(R.string.custom_theme_colors),
                                onClick = onNavigateToCustomTheme
                            )
                        }
                    }
                    if (!isMiuixEngine) {
                        SearchableSetting("theme.pure_black") {
                            SwitchSettingItem(
                                title = stringResource(R.string.pure_black),
                                checked = theme.isPureBlack,
                                onCheckedChange = { value ->
                                    updateTheme { it.copy(isPureBlack = value) }
                                }
                            )
                        }
                    }
                }
            }

            item("theme-fonts-background") {
                SplicedColumnGroup(title = stringResource(R.string.theme_fonts_and_background)) {
                    SearchableSetting("theme.font_setting") {
                        ClickableSettingItem(
                            title = stringResource(R.string.font_setting),
                            onClick = { onIntent(ThemeConfigIntent.ShowSheet(ThemeConfigSheet.Font)) }
                        )
                    }
                    SearchableSetting("theme.font_scale") {
                        SliderSettingItem(
                            title = stringResource(R.string.font_scale),
                            valueLabel = {
                                resources.getString(R.string.font_scale_summary, it / 10f)
                            },
                            value = appShell.fontScale.toFloat(),
                            defaultValue = 10f,
                            valueRange = 8f..16f,
                            steps = 7,
                            onValueChange = { value ->
                                onIntent(
                                    ThemeConfigIntent.SetFontScale(value.toInt())
                                )
                            }
                        )
                    }
                }
            }





            item("theme-eye-protection") {
                SplicedColumnGroup(title = stringResource(R.string.eye_protection)) {
                    SearchableSetting("theme.eye_protection_enabled") {
                        SwitchSettingItem(
                            title = stringResource(R.string.eye_protection_enabled),
                            description = stringResource(R.string.eye_protection_enabled_summary),
                            checked = theme.eyeProtectionEnabled,
                            onCheckedChange = { value ->
                                updateTheme { it.copy(eyeProtectionEnabled = value) }
                            }
                        )
                    }

                    SearchableSetting("theme.eye_protection_auto_night") {
                        SwitchSettingItem(
                            title = stringResource(R.string.eye_protection_auto_night),
                            description = stringResource(R.string.eye_protection_auto_night_summary),
                            checked = theme.eyeProtectionAutoNight,
                            onCheckedChange = { value ->
                                updateTheme { it.copy(eyeProtectionAutoNight = value) }
                            }
                        )
                    }

                    AnimatedVisibility(visible = theme.isEyeProtectionConfigured) {
                        Column(
                            verticalArrangement = Arrangement.spacedBy(2.dp)
                        ) {
                            SearchableSetting("theme.color_temperature") {
                                SliderSettingItem(
                                    title = stringResource(R.string.color_temperature),
                                    description = stringResource(
                                        R.string.color_temperature_summary,
                                        theme.colorTemperature
                                    ),
                                    value = theme.colorTemperature.toFloat(),
                                    defaultValue = 50f,
                                    valueRange = 0f..100f,
                                    onValueChange = { value ->
                                        updateTheme { it.copy(colorTemperature = value.toInt()) }
                                    }
                                )
                            }

                            SearchableSetting("theme.eye_protection_schedule") {
                                SwitchSettingItem(
                                    title = stringResource(R.string.eye_protection_schedule),
                                    description = stringResource(R.string.eye_protection_schedule_summary),
                                    checked = theme.eyeProtectionSchedule,
                                    onCheckedChange = { value ->
                                        updateTheme { it.copy(eyeProtectionSchedule = value) }
                                    }
                                )
                            }

                            AnimatedVisibility(visible = theme.eyeProtectionSchedule) {
                                Column(
                                    verticalArrangement = Arrangement.spacedBy(2.dp)
                                ) {
                                    SearchableSetting("theme.eye_protection_start_time") {
                                        ClickableSettingItem(
                                            title = stringResource(R.string.eye_protection_start_time),
                                            option = theme.eyeProtectionStartTime,
                                            onClick = {
                                                onIntent(
                                                    ThemeConfigIntent.RequestTimePicker(
                                                        ThemeTimeField.EyeProtectionStart,
                                                        theme.eyeProtectionStartTime,
                                                    )
                                                )
                                            }
                                        )
                                    }
                                    SearchableSetting("theme.eye_protection_end_time") {
                                        ClickableSettingItem(
                                            title = stringResource(R.string.eye_protection_end_time),
                                            option = theme.eyeProtectionEndTime,
                                            onClick = {
                                                onIntent(
                                                    ThemeConfigIntent.RequestTimePicker(
                                                        ThemeTimeField.EyeProtectionEnd,
                                                        theme.eyeProtectionEndTime,
                                                    )
                                                )
                                            }
                                        )
                                    }
                                }
                            }
                        }
                    }
                }
            }


            item("theme-reset-defaults") {
                SplicedColumnGroup {
                    SearchableSetting("theme.theme_config_reset_defaults") {
                        ClickableSettingItem(
                            title = stringResource(R.string.theme_config_reset_defaults),
                            description = stringResource(R.string.theme_config_reset_defaults_summary),
                            onClick = {
                                onIntent(
                                    ThemeConfigIntent.ShowDialog(ThemeConfigDialog.ResetDefaults)
                                )
                            }
                        )
                    }
                }
            }
        }
    }

    AppAlertDialog(
        show = state.activeDialog == ThemeConfigDialog.ResetDefaults,
        onDismissRequest = { onIntent(ThemeConfigIntent.DismissDialog) },
        title = stringResource(R.string.theme_config_reset_defaults),
        text = stringResource(R.string.theme_config_reset_defaults_confirm),
        confirmText = stringResource(R.string.reset),
        dismissText = stringResource(R.string.cancel),
        onConfirm = { onIntent(ThemeConfigIntent.ResetDefaults) },
        onDismiss = { onIntent(ThemeConfigIntent.DismissDialog) },
    )

    val timePickerDialog = state.activeDialog as? ThemeConfigDialog.TimePicker
    if (timePickerDialog != null) {
        TimePickerDialog(
            title = stringResource(
                when (timePickerDialog.field) {
                    ThemeTimeField.EyeProtectionStart -> R.string.eye_protection_start_time
                    ThemeTimeField.EyeProtectionEnd -> R.string.eye_protection_end_time
                }
            ),
            currentValue = timePickerDialog.currentValue,
            onDismissRequest = { onIntent(ThemeConfigIntent.DismissDialog) },
            onConfirm = { value ->
                onIntent(ThemeConfigIntent.SetTime(timePickerDialog.field, value))
                onIntent(ThemeConfigIntent.DismissDialog)
            },
        )
    }


    val backgroundImageSheet = state.activeSheet as? ThemeConfigSheet.BackgroundImage
    val backgroundImageTarget = backgroundImageSheet?.target
    fun requestImage(dark: Boolean) {
        when (backgroundImageTarget) {
            BackgroundImageTarget.App ->
                onIntent(ThemeConfigIntent.RequestBackgroundImage(dark))

            BackgroundImageTarget.LargeContainer ->
                onIntent(
                    ThemeConfigIntent.RequestContainerBackgroundImage(
                        ContainerBackgroundTarget.LargeContainer,
                        dark
                    )
                )

            BackgroundImageTarget.Item ->
                onIntent(
                    ThemeConfigIntent.RequestContainerBackgroundImage(
                        ContainerBackgroundTarget.Item,
                        dark
                    )
                )

            null -> Unit
        }
    }

    fun removeImage(dark: Boolean) {
        when (backgroundImageTarget) {
            BackgroundImageTarget.App ->
                onIntent(ThemeConfigIntent.RemoveBackground(dark))

            BackgroundImageTarget.LargeContainer ->
                onIntent(
                    ThemeConfigIntent.RemoveContainerBackground(
                        ContainerBackgroundTarget.LargeContainer,
                        dark
                    )
                )

            BackgroundImageTarget.Item ->
                onIntent(
                    ThemeConfigIntent.RemoveContainerBackground(
                        ContainerBackgroundTarget.Item,
                        dark
                    )
                )

            null -> Unit
        }
    }
    BackgroundImageManageSheet(
        show = backgroundImageSheet != null,
        onDismissRequest = { onIntent(ThemeConfigIntent.DismissSheet) },
        title = when (backgroundImageTarget) {
            BackgroundImageTarget.App -> stringResource(R.string.background_image)
            BackgroundImageTarget.LargeContainer -> "大容器背景图片"
            BackgroundImageTarget.Item -> "项目背景图片"
            null -> ""
        },
        lightPath = when (backgroundImageTarget) {
            BackgroundImageTarget.App -> theme.backgroundImageLight
            BackgroundImageTarget.LargeContainer -> theme.largeContainerBackgroundImageLight
            BackgroundImageTarget.Item -> theme.itemBackgroundImageLight
            null -> null
        },
        darkPath = when (backgroundImageTarget) {
            BackgroundImageTarget.App -> theme.backgroundImageDark
            BackgroundImageTarget.LargeContainer -> theme.largeContainerBackgroundImageDark
            BackgroundImageTarget.Item -> theme.itemBackgroundImageDark
            null -> null
        },
        extraOption = when (backgroundImageTarget) {
            BackgroundImageTarget.App -> BackgroundImageExtraOption.Blur(
                lightTitle = "日间背景图片虚化",
                darkTitle = "夜间背景图片虚化",
                lightValue = theme.backgroundImageBlurring,
                darkValue = theme.backgroundImageDarkBlurring,
                onLightChange = { value -> updateTheme { it.copy(backgroundImageBlurring = value) } },
                onDarkChange = { value -> updateTheme { it.copy(backgroundImageDarkBlurring = value) } },
            )

            BackgroundImageTarget.LargeContainer -> BackgroundImageExtraOption.Opacity(
                title = "大容器背景图透明度",
                value = theme.appColumnBackgroundOpacity,
                onValueChange = { value -> updateTheme { it.copy(appColumnBackgroundOpacity = value) } },
            )

            BackgroundImageTarget.Item -> BackgroundImageExtraOption.Opacity(
                title = "项目背景图透明度",
                value = theme.glassCardBackgroundOpacity,
                onValueChange = { value -> updateTheme { it.copy(glassCardBackgroundOpacity = value) } },
            )

            null -> null
        },
        onSelectLight = { requestImage(false) },
        onSelectDark = { requestImage(true) },
        onRemoveLight = { removeImage(false) },
        onRemoveDark = { removeImage(true) },
    )

    MainNavigationOrderSheet(
        show = state.activeSheet == ThemeConfigSheet.NavigationOrder,
        settings = appShell,
        onDismissRequest = { onIntent(ThemeConfigIntent.DismissSheet) },
        onSetVisible = { route, visible ->
            onIntent(ThemeConfigIntent.SetMainDestinationVisible(route, visible))
        },
        onSetOrder = { onIntent(ThemeConfigIntent.SetMainNavigationOrder(it)) },
    )

    NavIconManageSheet(
        show = state.activeSheet == ThemeConfigSheet.NavIcons,
        settings = appShell,
        onDismissRequest = { onIntent(ThemeConfigIntent.DismissSheet) },
        onSelectIcon = { onIntent(ThemeConfigIntent.RequestNavigationIcon(it)) },
        onClearIcon = { onIntent(ThemeConfigIntent.SelectNavigationIcon(it, "")) },
    )


    LauncherIconPickerSheet(
        show = state.activeSheet == ThemeConfigSheet.LauncherIcon,
        selectedValue = appShell.launcherIcon,
        onDismissRequest = { onIntent(ThemeConfigIntent.DismissSheet) },
        onValueChange = { onIntent(ThemeConfigIntent.SelectLauncherIcon(it)) }
    )

    ColorPickerSheet(
        show = state.activeSheet == ThemeConfigSheet.DividerColor,
        initialColor = theme.itemDividerColor,
        onDismissRequest = { onIntent(ThemeConfigIntent.DismissSheet) },
        onColorSelected = { value ->
            updateTheme { it.copy(itemDividerColor = value) }
            onIntent(ThemeConfigIntent.DismissSheet)
        }
    )

    val baseCardBorderColorSheet = state.activeSheet as? ThemeConfigSheet.BaseCardBorderColor
    ColorPickerSheet(
        show = baseCardBorderColorSheet != null,
        initialColor = if (baseCardBorderColorSheet?.dark == true) {
            theme.baseCardBorderColorNight
        } else {
            theme.baseCardBorderColor
        },
        onDismissRequest = { onIntent(ThemeConfigIntent.DismissSheet) },
        onColorSelected = { value ->
            updateTheme {
                if (baseCardBorderColorSheet?.dark == true) {
                    it.copy(baseCardBorderColorNight = value)
                } else {
                    it.copy(baseCardBorderColor = value)
                }
            }
            onIntent(ThemeConfigIntent.DismissSheet)
        }
    )

    FontSelectSheet(
        show = state.activeSheet == ThemeConfigSheet.Font,
        title = stringResource(R.string.font_setting),
        folderState = fontFolderState,
        selectedFontPath = theme.appFontPath,
        onDismissRequest = { onIntent(ThemeConfigIntent.DismissSheet) },
        onSelectFont = { onIntent(ThemeConfigIntent.SelectAppFont(it)) },
        onOpenFolderPicker = { onIntent(ThemeConfigIntent.RequestFontFolder) },
        startSheetAction = SheetAction(
            icon = Icons.Default.Delete,
            contentDescription = stringResource(R.string.clear),
            onClick = {
                onIntent(ThemeConfigIntent.ClearAppFont)
                onIntent(ThemeConfigIntent.DismissSheet)
            },
        ),
        folderIcon = Icons.Default.Add,
        folderContentDescription = stringResource(R.string.select_folder),
        emptyText = stringResource(R.string.theme_config_no_font_files),
    )

}

@Composable
private fun TextAnimationSettings(
    level: TextAnimationLevel,
    onLevelChange: (TextAnimationLevel) -> Unit,
) {
}

@Composable
private fun BaseCardBorderColorSettingItem(
    title: String,
    color: Int,
    onClick: () -> Unit,
) {
    ClickableSettingItem(
        title = title,
        option = if (color != 0) {
            "#${Integer.toHexString(color).uppercase()}"
        } else {
            stringResource(R.string.base_card_border_color_default)
        },
        onClick = onClick,
        trailingContent = {
            Box(
                modifier = Modifier
                    .size(28.dp)
                    .clip(CircleShape)
                    .background(
                        color.takeIf { it != 0 }?.let(::Color)
                            ?: LegadoTheme.colorScheme.outlineVariant
                    )
                    .border(1.dp, LegadoTheme.colorScheme.outlineVariant, CircleShape)
            )
        }
    )
}

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun ThemeModeSelector(
    selectedMode: String,
    onModeSelected: (String) -> Unit,
    enabled: Boolean = true,
) {
    val modes = listOf(
        Triple("0", stringResource(R.string.flow_sys), Icons.Filled.BrightnessMedium),
        Triple("1", stringResource(R.string.light_mode), Icons.Filled.LightMode),
        Triple("2", stringResource(R.string.dark_mode), Icons.Filled.DarkMode)
    )

    val selectedIndex = modes.indexOfFirst { it.first == selectedMode }
        .coerceAtLeast(0)

    Row(
        modifier = Modifier
            .fillMaxWidth()
            .alpha(if (enabled) 1f else 0.45f),
        horizontalArrangement = Arrangement.spacedBy(ButtonGroupDefaults.ConnectedSpaceBetween)
    ) {
        val modifiers = listOf(Modifier.weight(1.2f), Modifier.weight(1f), Modifier.weight(1f))

        modes.forEachIndexed { index, (value, label, icon) ->
            ToggleButton(
                checked = selectedIndex == index,
                onCheckedChange = { onModeSelected(value) },
                enabled = enabled,
                modifier = modifiers[index].semantics { role = Role.RadioButton },
                shapes = when (index) {
                    0 -> ButtonGroupDefaults.connectedLeadingButtonShapes()
                    modes.lastIndex -> ButtonGroupDefaults.connectedTrailingButtonShapes()
                    else -> ButtonGroupDefaults.connectedMiddleButtonShapes()
                }
            ) {
                Icon(imageVector = icon, contentDescription = null)
                Spacer(Modifier.size(ToggleButtonDefaults.IconSpacing))
                Text(text = label, overflow = TextOverflow.Ellipsis, maxLines = 1)
            }
        }
    }
}

@Composable
fun ThemeColorSelector(
    context: Context,
    themes: List<Pair<String, String>>,
    selectedTheme: String,
    isDark: Boolean,
    isAmoled: Boolean,
    paletteStyle: String?,
    customLightSeedColor: Int,
    customNightSeedColor: Int,
    onThemeSelected: (String) -> Unit,
    enabled: Boolean = true,
) {
    LazyRow(
        horizontalArrangement = Arrangement.spacedBy(16.dp),
        modifier = Modifier
            .fillMaxWidth()
            .alpha(if (enabled) 1f else 0.45f)
    ) {
        items(themes) { (label, value) ->
            ThemeColorButton(
                context = context,
                label = label,
                value = value,
                isSelected = selectedTheme == value,
                isDark = isDark,
                isAmoled = isAmoled,
                paletteStyle = paletteStyle,
                customLightSeedColor = customLightSeedColor,
                customNightSeedColor = customNightSeedColor,
                enabled = enabled,
                onClick = { onThemeSelected(value) }
            )
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ThemeColorButton(
    context: Context,
    label: String,
    value: String,
    isSelected: Boolean,
    isDark: Boolean,
    isAmoled: Boolean,
    paletteStyle: String?,
    customLightSeedColor: Int,
    customNightSeedColor: Int,
    enabled: Boolean = true,
    onClick: () -> Unit
) {
    // 配色方案由种子色实时生成，开销不小，缓存避免无关重组时重复计算
    val composeEngine = LegadoTheme.composeEngine
    val colors = remember(
        value, isDark, isAmoled, paletteStyle, customLightSeedColor, customNightSeedColor, composeEngine
    ) {
        getThemeColorPalette(
            context = context,
            value = value,
            isDark = isDark,
            isAmoled = isAmoled,
            paletteStyle = paletteStyle,
            customLightSeedColor = customLightSeedColor,
            customNightSeedColor = customNightSeedColor,
            composeEngine = composeEngine,
        )
    }
    val borderWidth by animateDpAsState(
        targetValue = if (isSelected) 2.dp else 0.dp,
        label = "borderWidth"
    )

    Column(
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Box(
            modifier = Modifier
                .size(64.dp)
                .clip(RoundedCornerShape(16.dp))
                .background(colors.surfaceContainer)
                .then(
                    if (isSelected) {
                        Modifier.border(
                            borderWidth,
                            LegadoTheme.colorScheme.primary,
                            RoundedCornerShape(16.dp)
                        )
                    } else {
                        Modifier
                    }
                )
                .clickable(enabled = enabled, role = Role.Button, onClick = onClick),
            contentAlignment = Alignment.Center,
        ) {
            Box(
                modifier = Modifier.fillMaxSize(),
                contentAlignment = Alignment.Center
            ) {
                Box(
                    modifier = Modifier.size(48.dp)
                ) {
                    Canvas(
                        modifier = Modifier.fillMaxSize()
                    ) {
                        drawArc(
                            color = colors.secondary,
                            startAngle = -90f,
                            sweepAngle = 180f,
                            useCenter = true,
                            size = size
                        )

                        drawArc(
                            color = colors.tertiary,
                            startAngle = 90f,
                            sweepAngle = 180f,
                            useCenter = true,
                            size = size
                        )
                    }

                    Box(
                        modifier = Modifier
                            .size(24.dp)
                            .clip(CircleShape)
                            .background(colors.primary)
                            .align(Alignment.Center)
                    )
                }

                if (isSelected) {
                    Box(
                        modifier = Modifier
                            .size(40.dp)
                            .clip(RoundedCornerShape(12.dp)),
                        contentAlignment = Alignment.Center
                    ) {
                        AppIcon(
                            imageVector = Icons.Default.Check,
                            contentDescription = null,
                            tint = LegadoTheme.colorScheme.onPrimary,
                            modifier = Modifier.size(24.dp)
                        )
                    }
                }
            }
        }

        Spacer(modifier = Modifier.height(12.dp))

        AppText(
            text = label,
            style = LegadoTheme.typography.labelSmall,
            color = if (isSelected) LegadoTheme.colorScheme.primary else LegadoTheme.colorScheme.onSurface
        )
    }
}

@Composable
fun ThemeCard(
    context: Context,
    value: String,
    isDark: Boolean,
    isAmoled: Boolean,
    paletteStyle: String?,
    customLightSeedColor: Int,
    customNightSeedColor: Int
) {
    val composeEngine = LegadoTheme.composeEngine
    val colors = remember(
        value, isDark, isAmoled, paletteStyle, customLightSeedColor, customNightSeedColor, composeEngine
    ) {
        getThemeColors(
            context = context,
            value = value,
            isDark = isDark,
            isAmoled = isAmoled,
            paletteStyle = paletteStyle,
            customLightSeedColor = customLightSeedColor,
            customNightSeedColor = customNightSeedColor,
            composeEngine = composeEngine,
        )
    }

    Column(
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Box(
            modifier = Modifier
                .width(128.dp)
                .height(256.dp)
                .clip(RoundedCornerShape(16.dp))
                .background(colors.surface)
                .border(1.dp, colors.primary, RoundedCornerShape(16.dp))
        ) {
            ConstraintLayout(
                modifier = Modifier.fillMaxSize()
            ) {
                val (colorTop, colorBook, colorBottom) = createRefs()

                Box(
                    modifier = Modifier
                        .size(width = 48.dp, height = 16.dp)
                        .constrainAs(colorTop) {
                            top.linkTo(parent.top, margin = 12.dp)
                            start.linkTo(parent.start, margin = 12.dp)
                        }
                        .clip(RoundedCornerShape(8.dp))
                        .background(colors.onSurfaceVariant)
                )

                Box(
                    modifier = Modifier
                        .size(width = 56.dp, height = 80.dp)
                        .constrainAs(colorBook) {
                            top.linkTo(colorTop.bottom, margin = 8.dp)
                            start.linkTo(colorTop.start)
                        }
                        .clip(RoundedCornerShape(8.dp))
                        .background(colors.secondaryContainer)
                ) {
                    Box(
                        modifier = Modifier
                            .align(Alignment.TopEnd)
                            .padding(4.dp)
                            .size(width = 16.dp, height = 12.dp)
                            .clip(RoundedCornerShape(4.dp))
                            .background(colors.secondary)
                    )
                }

                Box(
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(40.dp)
                        .constrainAs(colorBottom) {
                            bottom.linkTo(parent.bottom)
                            start.linkTo(parent.start, margin = 4.dp)
                            end.linkTo(parent.end, margin = 4.dp)
                        }
                        .background(colors.surfaceContainer)
                ) {
                    Box(
                        modifier = Modifier
                            .align(Alignment.Center)
                            .size(20.dp)
                            .clip(CircleShape)
                            .background(colors.primary)
                    )
                }
            }
        }
    }
}

data class ThemeColorPalette(
    val primary: Color,
    val secondary: Color,
    val tertiary: Color,
    val surfaceContainer: Color
)

data class ThemeColors(
    val primary: Color,
    val secondary: Color,
    val tertiary: Color,
    val surface: Color,
    val surfaceContainer: Color,
    val secondaryContainer: Color,
    val onSurface: Color,
    val onSurfaceVariant: Color
)

@SuppressLint("ResourceType")
private fun getThemeColorPalette(
    context: Context,
    value: String,
    isDark: Boolean,
    isAmoled: Boolean,
    paletteStyle: String?,
    materialVersion: String? = null,
    customLightSeedColor: Int = 0,
    customNightSeedColor: Int = 0,
    composeEngine: ComposeEngine,
): ThemeColorPalette {
    val appThemeMode = ThemeResolver.resolveThemeMode(value)
    val customSeedColor = if (isDark) customNightSeedColor else customLightSeedColor
    val colorScheme = ThemeEngine.getColorScheme(
        context = context,
        mode = appThemeMode,
        darkTheme = isDark,
        isAmoled = isAmoled,
        paletteStyle = paletteStyle,
        materialVersion = materialVersion,
        customSeedColor = customSeedColor,
        composeEngine = composeEngine,
    )

    return ThemeColorPalette(
        primary = colorScheme.primary,
        secondary = colorScheme.secondaryContainer,
        tertiary = colorScheme.tertiaryContainer,
        surfaceContainer = colorScheme.surfaceContainer
    )
}

@SuppressLint("ResourceType")
private fun getThemeColors(
    context: Context,
    value: String,
    isDark: Boolean,
    isAmoled: Boolean,
    paletteStyle: String?,
    materialVersion: String? = null,
    customLightSeedColor: Int = 0,
    customNightSeedColor: Int = 0,
    composeEngine: ComposeEngine,
): ThemeColors {
    val appThemeMode = ThemeResolver.resolveThemeMode(value)
    val customSeedColor = if (isDark) customNightSeedColor else customLightSeedColor
    val colorScheme = ThemeEngine.getColorScheme(
        context = context,
        mode = appThemeMode,
        darkTheme = isDark,
        isAmoled = isAmoled,
        paletteStyle = paletteStyle,
        materialVersion = materialVersion,
        customSeedColor = customSeedColor,
        composeEngine = composeEngine,
    )

    return ThemeColors(
        primary = colorScheme.primary,
        secondary = colorScheme.secondary,
        tertiary = colorScheme.tertiary,
        surface = colorScheme.surface,
        surfaceContainer = colorScheme.surfaceContainer,
        secondaryContainer = colorScheme.secondaryContainer,
        onSurface = colorScheme.onSurface,
        onSurfaceVariant = colorScheme.onSurfaceVariant
    )
}
