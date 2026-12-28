#!/usr/bin/env python3
"""批次 9j 修复：把 9j 折叠过头的声明恢复为 `if (false) ... else null` 形式。

9j 的第一版把 `val x = if (false) {...} else null` 压成 `val x = null`，Kotlin 推导为 Nothing?，
下游成员访问（.backdrop/.scrollBehavior/.summary 等）全部编译失败；本脚本对 7 个文件做定点还原。
幂等：新片段已在则跳过；全部落地后打印 PRUNE_SAME。
"""
import subprocess
import sys

PAIRS = {
    "app/src/main/java/io/legado/app/ui/book/read/ReadBookRouteScreen.kt": [
        (
            '    val selectionBackdrop = null\n',
            '    val selectionBackdrop = if (!isEInkMode && false &&\n        appUiConfiguration.theme.useHyperOs4Components &&\n        Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU\n    ) {\n        val layer = rememberGraphicsLayer()\n        remember(layer) { ReaderSelectionBackdrop(layer) }\n    } else null\n',
        ),
    ],
    "app/src/main/java/io/legado/app/ui/book/readaloud/ReadAloudBarCapsule.kt": [
        (
            '    val couiSurface = null\n',
            '    val couiSurface = if (false && isBlurEnabled && couiBackdrop != null &&\n        ThemeResolver.isCouiSupported()\n    ) {\n        val renderer = rememberCouiCapsuleRenderer()\n        if (renderer != null) {\n            couiFloatingCapsule(couiBackdrop, renderer, shadowAlpha = if (showCapsuleShadow) shadowStrength else 0f)\n        } else null\n    } else null\n',
        ),
        (
            '    val mochiBackdrop = null\n',
            '    val mochiBackdrop = if (false && isBlurEnabled) LocalMochiBackdrop.current else null\n',
        ),
    ],
    "app/src/main/java/io/legado/app/ui/main/MainScreen.kt": [
        (
            '    val mochiPageBackdrop = null\n',
            '    val mochiPageBackdrop = if (false && useLiquidGlass) rememberMochiBackdrop(LegadoTheme.colorScheme.background) else null\n',
        ),
        (
            '    val couiNavigation = null\n    val miuixPageBackdrop = null\n',
            '    val couiNavigation = if (false && useLiquidGlass &&\n        pageBackground.alpha == 1f && ThemeResolver.isCouiSupported()\n    ) {\n        val renderer = rememberCouiCapsuleRenderer()\n        if (renderer != null) {\n            val pageBackdrop = rememberCouiBackdrop {\n                drawRect(pageBackground)\n                drawContent()\n            }\n            remember(pageBackdrop, renderer) { CouiFloatingNavigation(pageBackdrop, renderer) }\n        } else null\n    } else null\n    val miuixPageBackdrop = if (false && useLiquidGlass) {\n        rememberMiuixLayerBackdrop(backgroundColor = floatingBarSurfaceColor)\n    } else null\n',
        ),
        (
            '    val mochiTabs = persistentListOf()\n',
            '    val mochiTabs = if (false) {\n        destinations.map { destination ->\n            val label = stringResource(destination.labelId)\n            val iconPath = mainUiState.resolvedIconPath(destination, selected = false, dark = isDark)\n            val selectedPath = mainUiState.resolvedIconPath(destination, selected = true, dark = isDark)\n            MochiTabItem(\n                label = label,\n                selectedIcon = { tint -> ProvideAppContentColor(tint) {\n                    NavigationIcon(destination, true, selectedPath, tint = tint)\n                } },\n                icon = { tint -> ProvideAppContentColor(tint) {\n                    NavigationIcon(destination, false, iconPath, tint = tint)\n                } },\n            )\n        }.toImmutableList()\n    } else {\n        persistentListOf()\n    }\n',
        ),
    ],
    "app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt": [
        (
            '    val couiBackdrop = null\n    val couiTopBarHost = null\n',
            '    val couiBackdrop = if (false && ThemeResolver.isCouiSupported() &&\n        nativeSamplingSupported && topBar != null\n    ) {\n        rememberCouiBackdrop {\n            drawRect(backdropBaseColor)\n            drawContent()\n        }\n    } else null\n    val couiTopBarHost = if (false && topBar != null) {\n        val view = LocalView.current\n        remember(couiBackdrop, view) { AppCouiTopBarHost(couiBackdrop, view) }\n    } else null\n',
        ),
        (
            '    val mochiScrollProgress = null\n    val mochiBackdrop = null\n',
            '    val mochiScrollProgress = if (false) remember { mutableStateOf<() -> Float>({ 1f }) } else null\n    val mochiBackdrop = if (false) {\n        rememberMochiBackdrop(backdropBaseColor)\n    } else null\n',
        ),
    ],
    "app/src/main/java/io/legado/app/ui/widget/components/FloatingBottomBar.kt": [
        (
            '    val mochiBackdrop = null\n',
            '    val mochiBackdrop = if (false && isBlurEnabled) LocalMochiBackdrop.current else null\n',
        ),
    ],
    "app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt": [
        (
            '    val couiColors = null\n',
            '    val couiColors = if (false) CouiPageDefaults.themeColors() else null\n',
        ),
        (
            '    val interactionSource = null\n',
            '    val interactionSource = if (false && hasAction) remember { MutableInteractionSource() } else null\n',
        ),
    ],
    "app/src/main/java/io/legado/app/ui/widget/components/settingItem/SwitchSettingItem.kt": [
        (
            '    val couiView = null\n',
            '    val couiView = if (false) LocalView.current else null\n',
        ),
    ],
}


def main() -> int:
    changed = 0
    for path, pairs in PAIRS.items():
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        orig = text
        for old, new in pairs:
            if old in text:
                text = text.replace(old, new, 1)
            elif new in text:
                continue
            else:
                print(f"PRUNE_WARN 9j-repair: {path} 找不到锚点（跳过，由编译报错暴露）")
        if text != orig:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            changed += 1
    if not changed:
        print("PRUNE_SAME 9j-repair: 9j 折叠过头已全部修复")
        return 0
    print(f"PRUNE_9J_REPAIR: {changed} 个文件")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9j-repair): 还原折叠过头导致类型推导失败的声明"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
