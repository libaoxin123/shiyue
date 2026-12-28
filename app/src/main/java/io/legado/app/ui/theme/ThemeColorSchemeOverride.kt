package io.legado.app.ui.theme

import androidx.compose.animation.animateColor
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.FiniteAnimationSpec
import androidx.compose.animation.core.tween
import androidx.compose.animation.core.updateTransition
import androidx.compose.material3.ColorScheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.remember
import androidx.compose.ui.graphics.Color
import top.yukonga.miuix.kmp.theme.ColorSchemeMode
import top.yukonga.miuix.kmp.theme.MiuixTheme
import top.yukonga.miuix.kmp.theme.ThemeController

fun ColorScheme.toLegadoColorScheme(
    customBgColor: Color = background,
    customFontColor: Color = onSurface,
    customTopBarColor: Color = surface,
    customNavBarColor: Color = surface,
    surfaceInput: Color = Color.Unspecified,
): LegadoColorScheme {
    return LegadoColorScheme(
        primary = primary,
        onPrimary = onPrimary,
        primaryContainer = primaryContainer,
        onPrimaryContainer = onPrimaryContainer,
        inversePrimary = inversePrimary,
        secondary = secondary,
        onSecondary = onSecondary,
        secondaryContainer = secondaryContainer,
        onSecondaryContainer = onSecondaryContainer,
        tertiary = tertiary,
        onTertiary = onTertiary,
        tertiaryContainer = tertiaryContainer,
        onTertiaryContainer = onTertiaryContainer,
        background = customBgColor,
        onBackground = customFontColor,
        surface = surface,
        onSurface = customFontColor,
        surfaceVariant = surfaceVariant,
        onSurfaceVariant = onSurfaceVariant,
        surfaceTint = surfaceTint,
        inverseSurface = inverseSurface,
        inverseOnSurface = inverseOnSurface,
        error = error,
        onError = onError,
        errorContainer = errorContainer,
        onErrorContainer = onErrorContainer,
        outline = outline,
        outlineVariant = outlineVariant,
        scrim = scrim,
        surfaceBright = surfaceBright,
        surfaceDim = surfaceDim,
        surfaceContainer = surfaceContainer,
        surfaceContainerHigh = surfaceContainerHigh,
        surfaceContainerHighest = surfaceContainerHighest,
        surfaceContainerLow = surfaceContainerLow,
        surfaceContainerLowest = surfaceContainerLowest,
        primaryFixed = primaryFixed,
        primaryFixedDim = primaryFixedDim,
        onPrimaryFixed = onPrimaryFixed,
        onPrimaryFixedVariant = onPrimaryFixedVariant,
        secondaryFixed = secondaryFixed,
        secondaryFixedDim = secondaryFixedDim,
        onSecondaryFixed = onSecondaryFixed,
        onSecondaryFixedVariant = onSecondaryFixedVariant,
        tertiaryFixed = tertiaryFixed,
        tertiaryFixedDim = tertiaryFixedDim,
        onTertiaryFixed = onTertiaryFixed,
        onTertiaryFixedVariant = onTertiaryFixedVariant,
        cardContainer = surfaceContainerLow,
        onCardContainer = primary,
        onSheetContent = surface,
        cardPrimaryContainer = primaryContainer,
        surfaceInput = surfaceInput
    )
}

fun ColorScheme.toLegadoColorScheme(): LegadoColorScheme {
    return toLegadoColorScheme(
        customBgColor = background,
        customFontColor = onSurface,
        customTopBarColor = surface,
        customNavBarColor = surface
    )
}

@Composable
fun ProvideColorSchemeOverride(
    colorScheme: ColorScheme,
    seedColor: Color = colorScheme.primary,
    overrideIsDark: Boolean? = null,
    content: @Composable () -> Unit,
) {
    val config = LocalAppUiConfiguration.current
    val themeSettings = config.theme
    val isEInkTheme = config.isEInkTheme
    val baseThemeMode = LocalLegadoThemeColors.current
    val surfaceInput = themeSettings.bookInfoInputColor
        .takeIf { it != 0 }
        ?.let(::Color)
        ?: Color.Unspecified
    val legadoColorScheme = remember(colorScheme, surfaceInput) {
        colorScheme.toLegadoColorScheme(surfaceInput = surfaceInput)
    }
    val resolvedIsDark = overrideIsDark ?: baseThemeMode.isDark
    val overrideThemeMode = remember(baseThemeMode, colorScheme, seedColor, resolvedIsDark) {
        baseThemeMode.copy(
            colorScheme = colorScheme,
            seedColor = seedColor,
            isDark = resolvedIsDark,
        )
    }
    val composeEngine = overrideThemeMode.composeEngine
    val miuixColorSchemeMode = remember(overrideThemeMode.themeMode) {
        overrideThemeMode.themeMode.toMiuixMonetMode()
    }
    val miuixPaletteStyle = remember(themeSettings.paletteStyle) {
        ThemeResolver.resolveMiuixPaletteStyle(themeSettings.paletteStyle)
    }
    val miuixColorSpec = remember(themeSettings.materialVersion, themeSettings.paletteStyle) {
        ThemeResolver.resolveMiuixColorSpec(
            themeSettings.materialVersion,
            themeSettings.paletteStyle,
        )
    }
    // 记录本次覆盖，供玻璃 sheet / dialog 把色板带进 root popup host 的独立 composition。
    val overrideState = remember(colorScheme, seedColor, resolvedIsDark) {
        ThemeOverrideState(
            seedColor = seedColor,
            colorScheme = colorScheme,
            isDark = resolvedIsDark,
        )
    }
    CompositionLocalProvider(
        LocalLegadoThemeColors provides overrideThemeMode,
        LocalLegadoColorScheme provides legadoColorScheme,
        LocalThemeOverride provides overrideState
    ) {
        MaterialTheme(
            colorScheme = colorScheme,
            typography = MaterialTheme.typography,
            shapes = MaterialTheme.shapes
        ) {
            content()
        }
    }
}
