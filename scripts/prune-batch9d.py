#!/usr/bin/env python3
"""拾阅批次 9d：顶栏族收敛为单一 Material 实现。

处理 ui/widget/components/topbar 下的三个分派文件：
- GlassTopAppBar.kt：删 Oxygen / Coui / Mochi / Miuix 四条 if 分支
- GlassSmallTopAppBar.kt：整文件重写为直接委托 GlassTopAppBar
- GlassMediumFlexibleTopAppBar.kt：删同样四条分支，并把 defaultScrollBehavior 收敛为 M3
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
BASE = "app/src/main/java/io/legado/app/ui/widget/components/topbar/"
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


def cut_block(path, anchor, repl, label):
    p = ROOT / path
    if not p.is_file():
        print(f"PRUNE_WARN {label}: 文件不存在")
        warnings.append(label)
        return
    src = p.read_text(encoding="utf-8")
    i = src.find(anchor)
    if i < 0:
        print(f"PRUNE_SAME {label}: 找不到锚点（可能已收敛）")
        return
    line_start = src.rfind("\n", 0, i) + 1
    end = match_brace(src, i)
    if end < 0:
        print(f"PRUNE_WARN {label}: 括号配对失败")
        warnings.append(label)
        return
    tail = end
    while tail < len(src) and src[tail] in "\r\n":
        tail += 1
    p.write_text(src[:line_start] + repl + src[tail:], encoding="utf-8")
    print(f"PRUNE_EDIT {label}")
    changed.append(label)


def drop_engine_branches(path, engine_exprs, label):
    p = ROOT / path
    if not p.is_file():
        print(f"PRUNE_WARN {label}: 文件不存在")
        warnings.append(label)
        return
    touched = 0
    for expr in engine_exprs:
        src = p.read_text(encoding="utf-8")
        anchor = f"if ({expr}) {{"
        if anchor not in src:
            continue
        i = src.find(anchor)
        line_start = src.rfind("\n", 0, i) + 1
        end = match_brace(src, i)
        if end < 0:
            print(f"PRUNE_WARN {label}: {expr} 括号配对失败")
            warnings.append(label)
            continue
        tail = end
        while tail < len(src) and src[tail] in "\r\n":
            tail += 1
        p.write_text(src[:line_start] + src[tail:], encoding="utf-8")
        touched += 1
    if touched:
        print(f"PRUNE_EDIT {label}（删 {touched} 条分支）")
        changed.append(label)
    else:
        print(f"PRUNE_SAME {label}: 已无引擎分支")


drop_engine_branches(
    BASE + "GlassTopAppBar.kt",
    [
        "composeEngine == ComposeEngine.Oxygen",
        "composeEngine == ComposeEngine.Coui",
        "composeEngine == ComposeEngine.Mochi",
        "composeEngine == ComposeEngine.Miuix",
    ],
    "glass-top-app-bar",
)

small = ROOT / BASE / "GlassSmallTopAppBar.kt"
SMALL_NEW = '''package io.legado.app.ui.widget.components.topbar

import androidx.compose.foundation.layout.RowScope
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier

/**
 * 小型玻璃顶栏：Material 实现与标准顶栏一致，仅保留入口以兼容现有调用点。
 */
@Composable
fun GlassSmallTopAppBar(
    title: String,
    modifier: Modifier = Modifier,
    navigationIcon: (@Composable () -> Unit)? = null,
    actions: @Composable RowScope.() -> Unit = {},
) {
    GlassTopAppBar(
        title = title,
        modifier = modifier,
        navigationIcon = navigationIcon,
        actions = actions,
    )
}
'''
if small.is_file() and "MiuixSmallTopAppBar" not in small.read_text(encoding="utf-8"):
    print("PRUNE_SAME glass-small-top-app-bar: 已是目标状态")
else:
    small.write_text(SMALL_NEW, encoding="utf-8")
    print("PRUNE_REWRITE glass-small-top-app-bar")
    changed.append("glass-small-top-app-bar")

drop_engine_branches(
    BASE + "GlassMediumFlexibleTopAppBar.kt",
    [
        "composeEngine == ComposeEngine.Oxygen",
        "composeEngine == ComposeEngine.Coui",
        "composeEngine == ComposeEngine.Mochi",
        "composeEngine == ComposeEngine.Miuix",
    ],
    "glass-medium-top-app-bar",
)

SCROLL_NEW = '''    fun defaultScrollBehavior(): GlassTopAppBarScrollBehavior {
        val configuration = LocalAppUiConfiguration.current
        return if (configuration.theme.useFlexibleTopAppBar) {
            val m3Behavior = TopAppBarDefaults.exitUntilCollapsedScrollBehavior()
            remember(m3Behavior) { M3GlassScrollBehavior(m3Behavior) }
        } else {
            val m3Behavior = TopAppBarDefaults.pinnedScrollBehavior()
            remember(m3Behavior) { M3GlassScrollBehavior(m3Behavior) }
        }
    }
'''
cut_block(
    BASE + "GlassMediumFlexibleTopAppBar.kt",
    "    fun defaultScrollBehavior(): GlassTopAppBarScrollBehavior {",
    SCROLL_NEW,
    "medium-scroll-behavior",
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
subprocess.run(["git", "commit", "-m", "prune(batch9d): 顶栏族收敛为单一 Material 实现"], check=True)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 9d 已提交")
