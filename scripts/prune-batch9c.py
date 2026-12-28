#!/usr/bin/env python3
"""拾阅批次 9c：拆掉主题层最后三处引擎分派。

1. ThemeColorSchemeOverride：删除 Miuix 控制器构造与 when 分派，只留 MaterialTheme。
   注意同文件末尾还有 animateColorSchemeAsState / toMiuixMonetMode 被别处复用，
   因此这里用大括号配对裁剪，绝不按行截断。
2. ThemeComponents：删除死代码 MiuixThemeWrapper。
3. MochiTheme.kt 里唯一被外部引用的 LocalMochiScrollBlurProgress 搬到独立小文件，
   随后删除 CouiTheme / MochiTheme / OxygenTheme 三个引擎专属主题文件。
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
BASE = "app/src/main/java/io/legado/app/ui/theme/"
changed, warnings = [], []


def match_brace(text, start):
    """从 start 之后第一个 '{' 开始做括号配对，返回配对 '}' 之后的位置。"""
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


cut_block(
    BASE + "ThemeColorSchemeOverride.kt",
    "    val miuixController = remember(",
    "",
    "override-miuix-controller",
)

OVERRIDE_PROVIDER = '''        MaterialTheme(
            colorScheme = colorScheme,
            typography = MaterialTheme.typography,
            shapes = MaterialTheme.shapes
        ) {
            content()
        }
'''
cut_block(
    BASE + "ThemeColorSchemeOverride.kt",
    "        when (composeEngine) {",
    OVERRIDE_PROVIDER,
    "override-provider",
)

cut_block(
    BASE + "ThemeComponents.kt",
    "@OptIn(ExperimentalMaterial3ExpressiveApi::class)\n@Composable\nfun MiuixThemeWrapper(",
    "",
    "miuix-wrapper",
)

local_file = ROOT / BASE / "MochiScrollBlurLocal.kt"
LOCAL_CONTENT = '''package io.legado.app.ui.theme

import androidx.compose.runtime.MutableState
import androidx.compose.runtime.compositionLocalOf

/** 滚动模糊进度：只有 Mochi 引擎会写入，Material 下恒为 null。 */
internal val LocalMochiScrollBlurProgress = compositionLocalOf<MutableState<() -> Float>?> { null }
'''
if local_file.is_file():
    print("PRUNE_SAME mochi-scroll-local: 已存在")
else:
    local_file.write_text(LOCAL_CONTENT, encoding="utf-8")
    print("PRUNE_ADD mochi-scroll-local")
    changed.append("mochi-scroll-local")

for name in ("CouiTheme.kt", "MochiTheme.kt", "OxygenTheme.kt"):
    p = ROOT / BASE / name
    if not p.is_file():
        print(f"PRUNE_SAME del {name}: 已不存在")
        continue
    p.unlink()
    print(f"PRUNE_DEL {name}")
    changed.append("del:" + name)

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
subprocess.run(["git", "commit", "-m", "prune(batch9c): 主题层彻底收敛，删除三套引擎主题文件"], check=True)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 9c 已提交")
