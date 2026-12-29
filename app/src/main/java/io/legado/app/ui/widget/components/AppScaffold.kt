package io.legado.app.ui.widget.components

import android.os.Build
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.consumeWindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FabPosition
import androidx.compose.material3.Scaffold
import androidx.compose.material3.ScaffoldDefaults
import androidx.compose.material3.contentColorFor
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.SideEffect
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.blur
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.LocalView
import androidx.compose.ui.unit.dp
import coil3.compose.AsyncImage
import com.kyant.backdrop.backdrops.layerBackdrop
import com.kyant.backdrop.backdrops.rememberCombinedBackdrop
import com.kyant.backdrop.backdrops.rememberLayerBackdrop
import dev.chrisbanes.haze.HazeState
import dev.chrisbanes.haze.hazeSource
import io.legado.app.domain.model.settings.hasBackgroundImage
import io.legado.app.ui.theme.ComposeEngine
import io.legado.app.ui.theme.LegadoTheme
import io.legado.app.ui.theme.LocalAppUiConfiguration
import io.legado.app.ui.theme.LocalHazeState
import io.legado.app.ui.theme.LocalTopBarBackdrop

/** Opaque canvas color for effects that can blend directly into a solid page. */
internal val LocalScaffoldBackgroundColor = staticCompositionLocalOf { Color.Unspecified }

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun AppScaffold(
    modifier: Modifier = Modifier,
    topBar: (@Composable () -> Unit)? = null,
    bottomBar: (@Composable () -> Unit)? = null,
    snackbarHost: @Composable () -> Unit = {},
    floatingActionButton: @Composable () -> Unit = {},
    floatingActionButtonPosition: FabPosition = FabPosition.End,
    contentColor: Color = contentColorFor(LegadoTheme.colorScheme.surface),
    contentWindowInsets: WindowInsets = ScaffoldDefaults.contentWindowInsets,
    alwaysDrawBehindBars: Boolean = false,
    /**
     * 内容不作为模糊 / 液态玻璃的采样源。
     *
     * haze 的 `hazeSource` 与液态玻璃的 `layerBackdrop` 都会把整棵内容录进 GraphicsLayer；
     * 内容里若有 AndroidView（WebView 等 interop view），Compose 会把它一并画进那张离屏
     * RenderNode（`AndroidViewHolder.draw` → `AndroidComposeView.drawAndroidView`）。
     * Chromium 在「把网页画进别人的图层」这条路径上不稳定，部分设备会表现为网页闪烁，
     * 因此 WebView 类页面必须把两个采样源一起关掉。
     */
    disableContentSampling: Boolean = false,
    /**
     * 页面级浮层（多选操作栏等），绘制在正文采样源**之外**。
     *
     * 浮层与正文采样源是兄弟节点，避免材质采样把浮层自己画进源图层。
     */
    overlay: @Composable BoxScope.() -> Unit = {},
    content: @Composable (PaddingValues) -> Unit
) {
    val isDark = LegadoTheme.isDark
    val configuration = LocalAppUiConfiguration.current
    val eInkGlobalMode = configuration.appShell.eInkGlobalMode
    val themeSettings = configuration.theme
    val hasImageBg = themeSettings.hasBackgroundImage(isDark)
    val composeEngine = LegadoTheme.composeEngine
    val hasBars = topBar != null || bottomBar != null
    val hazeState = if (composeEngine == ComposeEngine.Material && hasBars && themeSettings.enableBlur) {
        remember { HazeState() }
    } else null
    val nativeSamplingSupported = !eInkGlobalMode && !disableContentSampling &&
        Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU
    val liquidGlassEnabled = !eInkGlobalMode && composeEngine == ComposeEngine.Material &&
        topBar != null && themeSettings.topBarButtonStyle == "liquid"
    val backdropBaseColor = LegadoTheme.colorScheme.background
    val density = LocalDensity.current
    val contentDrawsBehindBars = alwaysDrawBehindBars || hazeState != null

    val containerColor = if (hasImageBg) {
        Color.Transparent
    } else {
        LegadoTheme.colorScheme.background
    }

    val topBarBackgroundBackdrop = if (liquidGlassEnabled) rememberLayerBackdrop {
        drawRect(backdropBaseColor)
        drawContent()
    } else null
    val topBarContentBackdrop = if (liquidGlassEnabled && !disableContentSampling) rememberLayerBackdrop() else null
    val topBarBackdrop = if (topBarBackgroundBackdrop != null && topBarContentBackdrop != null) {
        rememberCombinedBackdrop(topBarBackgroundBackdrop, topBarContentBackdrop)
    } else topBarBackgroundBackdrop

    CompositionLocalProvider(
        LocalHazeState provides hazeState,
        LocalTopBarBackdrop provides topBarBackdrop,
        LocalScaffoldBackgroundColor provides if (hasImageBg) Color.Unspecified else containerColor,
    ) {
        Box(modifier = modifier.fillMaxSize()) {

            Box(
                modifier = Modifier
                    .fillMaxSize()
                    .then(
                        if (topBarBackgroundBackdrop != null) {
                            Modifier.layerBackdrop(topBarBackgroundBackdrop)
                        } else {
                            Modifier
                        }
                    )
            ) {
                BackgroundImageContent(isDark = isDark, hazeState = hazeState)
            }

            Scaffold(
                modifier = Modifier.fillMaxSize(),
                topBar = {
                    if (topBar != null) {
                        topBar()
                    }
                },
                bottomBar = { bottomBar?.invoke() },
                snackbarHost = snackbarHost,
                floatingActionButton = {
                    floatingActionButton()
                },
                floatingActionButtonPosition = floatingActionButtonPosition,
                containerColor = containerColor,
                contentColor = contentColor,
                contentWindowInsets = contentWindowInsets
            ) { paddingValues ->
                val scaffoldPadding = paddingValues
                Box(modifier = Modifier.fillMaxSize()) {
                    Box(
                        modifier = Modifier
                            .fillMaxSize()
                            .then(
                                if (topBarContentBackdrop != null) {
                                    Modifier.layerBackdrop(topBarContentBackdrop)
                                } else {
                                    Modifier
                                }
                            )
                            .then(
                                if (hazeState != null && !disableContentSampling) Modifier.hazeSource(hazeState)
                                else Modifier
                            )
                            .then(
                                if (contentDrawsBehindBars) Modifier
                                else Modifier
                                    .padding(scaffoldPadding)
                                    .consumeWindowInsets(scaffoldPadding)
                            )
                    ) {

                        BackgroundImageContent(isDark = isDark, hazeState = hazeState)

                        content(
                            if (contentDrawsBehindBars) scaffoldPadding
                            else PaddingValues(0.dp)
                        )
                    }
                    // 页面级浮层画在正文采样源之外，与源图层是兄弟节点。
                    Box(modifier = Modifier.fillMaxSize(), content = overlay)
                }
            }
        }
    }
}

@Composable
private fun BackgroundImageContent(
    isDark: Boolean,
    hazeState: HazeState?
) {
    val themeSettings = LocalAppUiConfiguration.current.theme
    val hasImageBg = themeSettings.hasBackgroundImage(isDark)
    val bgImagePath = if (isDark) {
        themeSettings.backgroundImageDark
    } else {
        themeSettings.backgroundImageLight
    }
    val blur = if (isDark) {
        themeSettings.backgroundImageDarkBlurring
    } else {
        themeSettings.backgroundImageBlurring
    }

    if (hasImageBg && !bgImagePath.isNullOrBlank()) {
        if (hazeState != null) {
            AsyncImage(
                model = bgImagePath,
                contentDescription = null,
                imageLoader = org.koin.compose.koinInject(),
                modifier = Modifier
                    .fillMaxSize()
                    .hazeSource(hazeState),
                contentScale = ContentScale.Crop
            )
        } else {
            AsyncImage(
                model = bgImagePath,
                contentDescription = null,
                imageLoader = org.koin.compose.koinInject(),
                modifier = Modifier
                    .fillMaxSize()
                    .blur(blur.dp),
                contentScale = ContentScale.Crop
            )
        }
    }
}
