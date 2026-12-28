package io.legado.app.ui.config.themeConfig

import androidx.compose.runtime.Composable
import androidx.compose.ui.res.stringResource
import io.legado.app.R
import io.legado.app.domain.model.settings.AppShellSettings
import io.legado.app.domain.model.settings.ThemeSettings
import io.legado.app.feature.settings.search.SearchableSetting
import io.legado.app.ui.theme.ThemeResolver
import io.legado.app.ui.widget.components.settingItem.SwitchSettingItem

/**
 * 拾阅：顶栏 / 底栏外观项已收敛。
 *
 * 只留「元素模糊」一个全局开关和「显示导航栏」。
 * 弹性顶栏、合并按钮、液态玻璃、渐进模糊、模糊半径、不透明度、
 * Pager 顶栏、悬浮底栏等纯外观微调全部删除——它们不改变任何阅读行为，
 * 却占掉了主题页一半的行数。
 */
@Composable
internal fun TopBarSettingsSection(
    theme: ThemeSettings,
    onIntent: (ThemeConfigIntent) -> Unit,
) {
    fun updateTheme(transform: (ThemeSettings) -> ThemeSettings) =
        onIntent(ThemeConfigIntent.UpdateTheme(transform))

    val nativeEffectsSupported = ThemeResolver.isBlurSupported()
    SearchableSetting("theme.is_blur_enable") {
        SwitchSettingItem(
            title = stringResource(R.string.is_blur_enable),
            checked = nativeEffectsSupported && theme.enableBlur,
            enabled = nativeEffectsSupported,
            onCheckedChange = { checked ->
                updateTheme { current -> current.copy(enableBlur = checked) }
            },
        )
    }
}

@Composable
internal fun BottomBarSettingsSection(
    appShell: AppShellSettings,
    theme: ThemeSettings,
    useNavigationRail: Boolean,
    onIntent: (ThemeConfigIntent) -> Unit,
    navigationAppearance: @Composable () -> Unit = {},
) {
    SearchableSetting("theme.show_bottom_nav") {
        SwitchSettingItem(
            title = stringResource(R.string.show_bottom_nav),
            description = stringResource(R.string.be_swiped),
            checked = appShell.showBottomView,
            onCheckedChange = { onIntent(ThemeConfigIntent.SetShowBottomView(it)) },
        )
    }
    if (!appShell.showBottomView) return
    navigationAppearance()
}
