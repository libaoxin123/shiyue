#!/usr/bin/env python3
"""拾阅批次 9a：UI 引擎归一（主题壳层）。

运行时早已硬编码 Material（ThemeResolver.resolveComposeEngine 恒返回 Material），
本批把 AppTheme / ThemeEngine 里残留的 5 套引擎分派收敛为单一 Material 路径。

注意：ThemeColorSchemeOverride.kt 不动。它的 when 分派在文件末尾，
按行截断会误删同文件里的 animateColorSchemeAsState / toMiuixMonetMode，
这些函数被书籍详情页等复用，留到 9c 逐函数搬迁后再删。
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
BASE = "app/src/main/java/io/legado/app/ui/theme/"
changed, warnings = [], []


def cut(path, start_anchor, end_anchor, repl, label):
    p = ROOT / path
    if not p.is_file():
        print(f"PRUNE_WARN {label}: 文件不存在")
        warnings.append(label)
        return
    src = p.read_text(encoding="utf-8")
    i = src.find(start_anchor)
    if i < 0:
        print(f"PRUNE_SAME {label}: 找不到起始锚点（可能已收敛）")
        return
    j = src.find(end_anchor, i)
    if j < 0:
        print(f"PRUNE_WARN {label}: 找不到结束锚点")
        warnings.append(label)
        return
    p.write_text(src[:i] + repl + src[j:], encoding="utf-8")
    print(f"PRUNE_EDIT {label}")
    changed.append(label)


APP_THEME_BLOCK = '''        MaterialThemeWrapper(
            themeColors = themeColors,
            customFontFamily = customFontFamily,
            applyBackground = applyBackground,
        ) {
            effectiveContent()
        }
    }
}

'''

cut(
    BASE + "AppTheme.kt",
    "        when (themeColors.composeEngine) {",
    "private object NoIndication",
    APP_THEME_BLOCK,
    "app-theme",
)

ENGINE_BLOCK = '''        val baseColorScheme = resolveBaseColorScheme(
            context = context,
            mode = resolvedMode,
            darkTheme = darkTheme,
            paletteStyle = paletteStyle,
            materialVersion = materialVersion,
            customSeedColor = customSeedColor,
            customContrast = customContrast,
        )
        val colors = baseColorScheme.applyAmoledIfNeeded(darkTheme = darkTheme, isAmoled = isAmoled)
        return colors.applyTransparentIfNeeded(mode = resolvedMode, forceOpaque = forceOpaque)
    }

'''

cut(
    BASE + "ThemeEngine.kt",
    "        val useOxygenDefaults = composeEngine == ComposeEngine.Oxygen && useBuiltInPalette",
    "    private fun resolveMode(",
    ENGINE_BLOCK,
    "theme-engine",
)

print(f"PRUNE_SUMMARY 改动 {len(changed)} 处，warnings={warnings}")
if not changed:
    raise SystemExit(0)

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    ["git", "config", "user.email",
     "41898282+github-actions[bot]@users.noreply.github.com"],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(["git", "commit", "-m", "prune(batch9a): 主题壳层收敛为单一 Material 引擎"], check=True)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 9a 已提交")
