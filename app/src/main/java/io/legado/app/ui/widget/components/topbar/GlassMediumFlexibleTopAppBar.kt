package io.legado.app.ui.widget.components.topbar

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
        val configuration = LocalAppUiConfiguration.current
        return if (configuration.theme.useFlexibleTopAppBar) {
            val m3Behavior = TopAppBarDefaults.exitUntilCollapsedScrollBehavior()
            remember(m3Behavior) { M3GlassScrollBehavior(m3Behavior) }
        } else {
            val m3Behavior = TopAppBarDefaults.pinnedScrollBehavior()
            remember(m3Behavior) { M3GlassScrollBehavior(m3Behavior) }
        }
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
