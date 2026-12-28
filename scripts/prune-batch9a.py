#!/usr/bin/env python3
"""拾阅批次 9a：UI 引擎归一（主题层）。

运行时早已硬编码 Material（ThemeResolver.resolveComposeEngine 恒返回 Material），
但 AppTheme / ThemeColorSchemeOverride / ThemeEngine 里仍留着 5 套引擎的分派分支。
本批把三处分派收敛成单一 Material 路径，并删除 Miuix 控制器的构造。
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
BASE = "app/src/main/java/io/legado/app/ui/theme/"
changed, warnings = [], []


def cut(path, start_anchor, end_anchor, repl, label, tail=False):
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
    j = src.rfind(end_anchor) if tail else src.find(end_anchor, i)
    if j < 0 or j < i:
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

# ---- ThemeColorSchemeOverride：按行裁剪（该文件里 when 出现两次，必须定位到渲染处）
p = ROOT / BASE / "ThemeColorSchemeOverride.kt"
if not p.is_file():
    print("PRUNE_WARN theme-override: 文件不存在")
    warnings.append("theme-override")
else:
    lines = p.read_text(encoding="utf-8").splitlines(keepends=True)

    def find_line(pred, reverse=False):
        it = range(len(lines) - 1, -1, -1) if reverse else range(len(lines))
        for idx in it:
            if pred(lines[idx]):
                return idx
        return -1

    ctrl_start = find_line(lambda s: s.startswith("    val miuixController = remember("))
    comment_idx = find_line(lambda s: s.startswith("    // 记录本次覆盖"))
    provider_start = find_line(
        lambda s: s.startswith("        when (composeEngine) {"), reverse=True
    )
    if ctrl_start < 0 or comment_idx < 0 or provider_start < 0 or provider_start < comment_idx:
        print("PRUNE_WARN theme-override: 锚点缺失")
        warnings.append("theme-override")
    else:
        provider_block = (
            "        MaterialTheme(\n"
            "            colorScheme = colorScheme,\n"
            "            typography = MaterialTheme.typography,\n"
            "            shapes = MaterialTheme.shapes\n"
            "        ) {\n"
            "            content()\n"
            "        }\n"
            "    }\n"
            "}\n"
        )
        new_lines = (
            lines[:ctrl_start]
            + lines[comment_idx:provider_start]
            + [provider_block]
        )
        p.write_text("".join(new_lines), encoding="utf-8")
        print("PRUNE_EDIT theme-override")
        changed.append("theme-override")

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

# ---- 三个引擎专属主题文件在收敛后已无任何引用，直接删除
DEL = [
    BASE + "CouiTheme.kt",
    BASE + "MochiTheme.kt",
    BASE + "OxygenTheme.kt",
]
for rel in DEL:
    p = ROOT / rel
    if not p.is_file():
        print(f"PRUNE_SAME del {rel}: 已不存在")
        continue
    p.unlink()
    print(f"PRUNE_DEL {rel}")
    changed.append("del:" + rel)

if not changed:
    raise SystemExit(0)

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    ["git", "config", "user.email",
     "41898282+github-actions[bot]@users.noreply.github.com"],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(["git", "commit", "-m", "prune(batch9a): 主题层收敛为单一 Material 引擎"], check=True)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 9a 已提交")
