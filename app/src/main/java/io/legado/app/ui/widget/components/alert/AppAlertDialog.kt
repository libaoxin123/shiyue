package io.legado.app.ui.widget.components.alert

import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.AlertDialogDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.SideEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalView
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.DialogProperties
import androidx.compose.ui.window.DialogWindowProvider
import io.legado.app.ui.theme.LegadoTheme
import io.legado.app.ui.theme.LegadoTheme.composeEngine
import io.legado.app.ui.theme.LocalAppUiConfiguration
import io.legado.app.ui.theme.ThemeResolver
import io.legado.app.ui.theme.ProvideAppDensity
import io.legado.app.ui.theme.ProvidePopupThemeOverride
import io.legado.app.ui.theme.rememberPopupThemeOverride
import kotlinx.collections.immutable.persistentListOf
import io.legado.app.ui.widget.components.LocalAppGlassOverlay
import io.legado.app.ui.widget.components.button.PrimaryButton
import io.legado.app.ui.widget.components.button.SecondaryButton
import top.yukonga.miuix.kmp.window.WindowDialog

/**
 * 通用弹窗容器，按当前 [composeEngine] 分发至对应主题/引擎实现。
 *
 * 跨引擎契约说明：
 * - [contentMaxHeight]：为弹窗内容区设置最大高度上限。`Material` / `Oxygen` 引擎作用于
 *   `text + content` 整体滚动区；`Miuix` / `Mochi` / `Coui` 的 `text` / `summary` / `message`
 *   由引擎槽位各自渲染，因此 [contentMaxHeight] 仅作用于自定义 [content] 槽位（`Mochi` 会在
 *   内容超限时由正文区域承载垂直滚动并保持底部操作行固定可见）。
 * - [fixedContentHeight]：仅在 [contentMaxHeight] 非 `null` 时生效；启用后将原本的
 *   `heightIn(max = contentMaxHeight)` + 外层 `verticalScroll` 切换为精确的 `height(contentMaxHeight)`，
 *   此时不附加外层垂直滚动，由内部自滚动列表（如 `LazyColumn`）自行承接滚动。
 *   当 [contentMaxHeight] 为 `null` 时忽略该开关并保留常规滚动语义。
 * - [actionTopPadding]：操作按钮行顶部间距；仅对由本组件自绘操作行的引擎（`Miuix`、`Mochi`）生效，
 *   其余引擎沿用平台原生动作区间距并忽略此参数。
 * - [dismissible]：为 `false` 时禁止点击遮罩或按返回键触发 [onDismissRequest]，并隐藏 `Mochi`
 *   浮层的无障碍关闭语义与 Escape 关闭动作。
 *   **已知限制（`Miuix`）**：`modules/miuix` 为锁定版本的外部子模块，其 `DialogContentLayout`
 *   仍会始终注册返回手势/遮罩 `Dismiss` 无障碍语义；本组件通过 `safeOnDismissRequest` 与
 *   `WindowDialog(onDismissRequest = null)` 保证 `dismissible = false` 时不会触发关闭回调，
 *   容器级交互与语义收敛需等待上游 `HapeLee/miuix` 修复。
 */
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun AppAlertDialog(
    modifier: Modifier = Modifier,
    show: Boolean,
    onDismissRequest: () -> Unit,
    title: String? = null,
    text: String? = null,
    content: (@Composable () -> Unit)? = null,
    confirmText: String = "确定", // 默认文字
    onConfirm: (() -> Unit)? = null,
    /** 确定按钮是否可点：表单类弹窗里输入还不合法时置 false，而不是点了才弹一句提示。 */
    confirmEnabled: Boolean = true,
    dismissText: String = "取消",
    onDismiss: (() -> Unit)? = null,
    contentMaxHeight: Dp? = null,
    fixedContentHeight: Boolean = false,
    actionTopPadding: Dp? = null,
    /** 为 false 时禁止点遮罩或按返回键关闭（用于进行中的备份/恢复等不可中断进度弹窗）。 */
    dismissible: Boolean = true,
) {
    val safeOnDismissRequest: () -> Unit = {
        if (dismissible) onDismissRequest()
    }
    val uiConfig = LocalAppUiConfiguration.current
    val isEInkTheme = uiConfig.isEInkTheme
    if (show) {
        AlertDialog(
            onDismissRequest = safeOnDismissRequest,
            properties = DialogProperties(
                dismissOnBackPress = dismissible,
                dismissOnClickOutside = dismissible,
            ),
            modifier = modifier.then(
                if (isEInkTheme) {
                    Modifier.border(
                        width = 1.dp,
                        color = LegadoTheme.colorScheme.outline,
                        shape = AlertDialogDefaults.shape,
                    )
                } else {
                    Modifier
                }
            ),
            containerColor = LegadoTheme.colorScheme.surfaceContainer,
            iconContentColor = LegadoTheme.colorScheme.primary,
            titleContentColor = LegadoTheme.colorScheme.onSurface,
            textContentColor = LegadoTheme.colorScheme.onSurfaceVariant,
            tonalElevation = if (isEInkTheme) 0.dp else AlertDialogDefaults.TonalElevation,
            title = title?.let { { ProvideAppDensity { Text(text = it) } } },
            text = {
                DisableEInkDialogWindowEffects()
                ProvideAppDensity {
                    Column(
                        modifier = dialogContentModifier(
                            contentMaxHeight = contentMaxHeight,
                            fixedContentHeight = fixedContentHeight,
                        )
                    ) {
                        if (text != null) {
                            SelectionContainer {
                                Text(
                                    text = text,
                                    modifier = Modifier.padding(bottom = if (content != null) 16.dp else 0.dp)
                                )
                            }
                        }
                        if (content != null) {
                            content()
                        }
                    }
                }
            },
            confirmButton = {
                if (onConfirm != null) {
                    ProvideAppDensity {
                        PrimaryButton(
                            onClick = onConfirm,
                            enabled = confirmEnabled,
                            text = confirmText
                        )
                    }
                }
            },
            dismissButton = {
                if (onDismiss != null) {
                    ProvideAppDensity {
                        SecondaryButton(
                            onClick = {
                                onDismiss()
                            },
                            text = dismissText
                        )
                    }
                }
            }
        )
    }
}

/**
 * 专为 nullable 数据设计的 [AppAlertDialog] 重载。
 * 当 [data] 不为 `null` 时显示弹窗；当 [data] 变为 `null` 时，自动缓存最后一次数据并播放退出动画。
 *
 * @see AppAlertDialog 各跨引擎布局与关闭参数的详细语义约束请见主重载文档。
 */
@Composable
fun <T> AppAlertDialog(
    data: T?,
    onDismissRequest: () -> Unit,
    title: String? = null,
    text: String? = null,
    textProvider: @Composable (T.() -> String)? = null,
    confirmText: String = "确定",
    onConfirm: ((T) -> Unit)? = null,
    confirmEnabled: Boolean = true,
    dismissText: String = "取消",
    onDismiss: (() -> Unit)? = null,
    modifier: Modifier = Modifier,
    contentMaxHeight: Dp? = null,
    fixedContentHeight: Boolean = false,
    actionTopPadding: Dp? = null,
    dismissible: Boolean = true,
    content: (@Composable (T) -> Unit)? = null,
) {
    var cachedData by remember { mutableStateOf(data) }

    if (data != null) {
        cachedData = data
    }

    val currentData = cachedData
    if (currentData != null) {
        val currentText = text ?: textProvider?.invoke(currentData)
        var lastValidText by remember { mutableStateOf(currentText) }
        
        if (currentText != null) {
            lastValidText = currentText
        }

        AppAlertDialog(
            show = data != null,
            onDismissRequest = onDismissRequest,
            title = title,
            text = currentText ?: lastValidText,
            modifier = modifier,
            confirmText = confirmText,
            onConfirm = onConfirm?.let { { it(currentData) } },
            confirmEnabled = confirmEnabled,
            dismissText = dismissText,
            onDismiss = onDismiss,
            contentMaxHeight = contentMaxHeight,
            fixedContentHeight = fixedContentHeight,
            actionTopPadding = actionTopPadding,
            dismissible = dismissible,
            content = content?.let { { it(currentData) } },
        )
    }
}

@Composable
private fun dialogContentModifier(
    contentMaxHeight: Dp?,
    fixedContentHeight: Boolean,
    enableScrollWhenUnfixed: Boolean = true,
): Modifier {
    val effectiveFixedHeight = contentMaxHeight != null && fixedContentHeight
    val heightModifier = when {
        contentMaxHeight == null -> Modifier
        effectiveFixedHeight -> Modifier.height(contentMaxHeight)
        else -> Modifier.heightIn(max = contentMaxHeight)
    }
    return heightModifier.then(
        if (!enableScrollWhenUnfixed || effectiveFixedHeight) {
            Modifier
        } else {
            Modifier.verticalScroll(rememberScrollState())
        }
    )
}

/**
 * 全局电纸书模式下禁用 Compose Dialog / BottomSheet 宿主窗口自带的淡入淡出过渡与渐变遮罩，
 * 避免独立 Window 未继承父窗口 Recomposer 缩放而仍残留渐显动画。
 */
@Composable
internal fun DisableEInkDialogWindowEffects() {
    if (!LocalAppUiConfiguration.current.appShell.eInkGlobalMode) return
    val view = LocalView.current
    SideEffect {
        val window = generateSequence(view.parent) { it.parent }
            .filterIsInstance<DialogWindowProvider>()
            .firstOrNull()
            ?.window
            ?: return@SideEffect
        if (window.attributes.windowAnimations != 0) {
            window.setWindowAnimations(0)
        }
    }
}
