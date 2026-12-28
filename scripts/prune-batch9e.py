#!/usr/bin/env python3
"""拾阅批次 9e：组件基座收敛（图标 + 自适应间距）。

- AppIcons.kt：每个图标的 when(engine) 取 else（Material）分支，删掉 Oxygen/Miuix/Coui 三种取图；
  mainDestination 只保留 Material 的 selected/unselected 两态。
- AdaptivePadding.kt：所有 `if (composeEngine == ComposeEngine.Miuix) A else B` 取 B，
  `bookshelfCoverScreenMargin` 恒为 16dp，沉浸网格分支按 Material 口径固定。
"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(".")
ICONS = "app/src/main/java/io/legado/app/ui/widget/components/icon/AppIcons.kt"
PADDING = "app/src/main/java/io/legado/app/ui/theme/AdaptivePadding.kt"
changed, warnings = [], []


def match_brace(text, start):
    i = text.find("{", start)
    if i < 0:
        return -1
    depth = 0
    for idx in range(i, len(text)):
        ch = text[idx]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return idx + 1
    return -1


p = ROOT / ICONS
if not p.is_file():
    print("PRUNE_WARN app-icons: 文件不存在")
    warnings.append("app-icons")
else:
    src = p.read_text(encoding="utf-8")
    if "MiuixIcons" not in src and "CouiIcons" not in src:
        print("PRUNE_SAME app-icons: 已是 Material 单实现")
    else:
        src = src.replace(
            "fun leadingOrNull(icon: ImageVector): ImageVector? = when (engine) {\n"
            "        ComposeEngine.Coui -> null\n"
            "        else -> icon\n"
            "    }",
            "fun leadingOrNull(icon: ImageVector): ImageVector? = icon",
        )
        prop_re = re.compile(
            r"get\(\) = when \(engine\) \{\n"
            r"(?:            ComposeEngine\.\w+ -> [^\n]*\n)+"
            r"            else -> ([^\n]+)\n"
            r"        \}"
        )
        src, n_props = prop_re.subn(r"get() = \1", src)
        anchor = "    fun mainDestination(destination: MainDestination, selected: Boolean): ImageVector {"
        i = src.find(anchor)
        if i >= 0:
            line_start = src.rfind("\n", 0, i) + 1
            end = match_brace(src, i)
            new_body = '''    fun mainDestination(destination: MainDestination, selected: Boolean): ImageVector =
        when (destination) {
            MainDestination.Home -> if (selected) Icons.Default.Home else Icons.Outlined.Home
            MainDestination.Bookshelf -> if (selected) {
                Icons.AutoMirrored.Filled.LibraryBooks
            } else {
                Icons.AutoMirrored.Outlined.LibraryBooks
            }

            MainDestination.Explore -> if (selected) Icons.Default.Explore else Icons.Outlined.Explore
            MainDestination.Rss -> if (selected) Icons.Default.RssFeed else Icons.Outlined.RssFeed
            MainDestination.My -> if (selected) Icons.Default.Person else Icons.Outlined.Person
        }
'''
            src = src[:line_start] + new_body + src[end:]
        else:
            print("PRUNE_WARN app-icons: mainDestination 锚点缺失")
            warnings.append("app-icons-main")

        src = src.replace(
            "    private val engine: ComposeEngine\n        @Composable\n        get() = LegadoTheme.composeEngine\n\n",
            "",
        )
        for line in (
            "import com.itos.coui.icons.CouiIcons\n",
            "import io.legado.app.ui.theme.ComposeEngine\n",
            "import io.legado.app.ui.theme.LegadoTheme\n",
            "import io.oxygenx.icons.material.MaterialSymbols\n",
        ):
            src = src.replace(line, "")
        src = "\n".join(
            ln for ln in src.split("\n")
            if not ln.startswith("import top.yukonga.miuix.kmp.icon")
        ) + ("\n" if src.endswith("\n") else "")
        p.write_text(src, encoding="utf-8")
        print(f"PRUNE_EDIT app-icons（属性 {n_props} 处）")
        changed.append("app-icons")

p = ROOT / PADDING
if not p.is_file():
    print("PRUNE_WARN adaptive-padding: 文件不存在")
    warnings.append("adaptive-padding")
else:
    src = p.read_text(encoding="utf-8")
    if "ComposeEngine" not in src:
        print("PRUNE_SAME adaptive-padding: 已无引擎分支")
    else:
        inline_re = re.compile(
            r"if \(composeEngine == ComposeEngine\.Miuix\) "
            r"([A-Za-z0-9_.\s+]+?) else ([A-Za-z0-9_.\s+]+)"
        )
        src, n_inline = inline_re.subn(r"\2", src)
        src, n_multiline = re.subn(
            r"val horizontal =\n        if \(composeEngine == ComposeEngine\.Miuix\) "
            r"miuixHorizontal else m3Horizontal",
            "val horizontal = m3Horizontal",
            src,
        )
        src = src.replace(
            "@Composable\nfun bookshelfCoverScreenMargin(): Dp = when (composeEngine) {\n"
            "    ComposeEngine.Miuix, ComposeEngine.Coui -> 12.dp\n"
            "    else -> 16.dp\n"
            "}",
            "@Composable\nfun bookshelfCoverScreenMargin(): Dp = 16.dp",
        )
        src = src.replace(
            "    val sidePadding = when {\n"
            "        edgeToEdge -> 0.dp\n"
            "        composeEngine == ComposeEngine.Miuix -> 6.dp + horizontal\n"
            "        else -> 4.dp + horizontal\n"
            "    }",
            "    val sidePadding = if (edgeToEdge) 0.dp else 4.dp + horizontal",
        )
        p.write_text(src, encoding="utf-8")
        print(f"PRUNE_EDIT adaptive-padding（内联 {n_inline} 处，跨行 {n_multiline} 处）")
        changed.append("adaptive-padding")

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
subprocess.run(["git", "commit", "-m", "prune(batch9e): 图标与自适应间距收敛为 Material 单实现"], check=True)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 9e 已提交")
