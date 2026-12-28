#!/usr/bin/env python3
"""批次 9l3：顶栏族去引擎化。

- `BookInfoTransparentTopAppBar`：去掉 `isMiuix` / `isMochi` 两个恒 false 常量与它们的死分支，
  顶栏只剩 `MediumFlexibleTopAppBar` 一条路径；
- `GlassTopAppBarDefaults.getMiuixAppBarColor()`（Miuix 专用配色）随之无人调用，一并删除；
- 清理 GlassTopAppBar / GlassMediumFlexibleTopAppBar / BookInfoScreen 里已失效的引擎 import；
- 删除 `mochi/MochiTitleBar.kt`（`AppMochiTitleBar`、`ProvideMochiScrollBlurProgress` 已无调用方）。

所有删除都走大括号配对，并校验每个文件 `{}`/`()` 增量不变。
"""
import os
import re
import subprocess
import sys

ROOT = "app/src/main/java/io/legado/app"


def skip_string(text, i):
    j = i + 1
    while j < len(text):
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if c == '"':
            return j + 1
        j += 1
    return j


def match_brace(text, i):
    depth = 0
    j = i
    while j < len(text):
        c = text[j]
        if c == '"':
            j = skip_string(text, j)
            continue
        if text.startswith("//", j):
            k = text.find("\n", j)
            j = len(text) if k < 0 else k
            continue
        if text.startswith("/*", j):
            k = text.find("*/", j + 2)
            j = len(text) if k < 0 else k + 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


def deltas(text):
    s = re.sub(r"//.*", "", text)
    s = re.sub(r"/\*.*?\*/", "", s, flags=re.S)
    s = re.sub(r'"(?:\\.|[^"\\])*"', '""', s)
    s = re.sub(r"'(?:\\.|[^'\\])*'", "''", s)
    return (s.count("{") - s.count("}"), s.count("(") - s.count(")"))


def line_bounds(text, pos):
    start = text.rfind("\n", 0, pos) + 1
    end = text.find("\n", pos)
    return start, (len(text) if end < 0 else end)


def drop_line_exact(text, line, warn):
    """删除一行（需在全文唯一出现）。"""
    hits = [m.start() for m in re.finditer(r"(?m)^" + re.escape(line) + r"[ \t]*$", text)]
    if len(hits) != 1:
        warn.append(f"找不到/不唯一：{line[:60]}")
        return text
    start = hits[0]
    end = text.find("\n", start)
    return text[:start] + (text[end + 1:] if end >= 0 else "")


def drop_line_all(text, line, warn):
    """删除所有完全等于该行（含缩进）的行。"""
    pat = re.compile(r"(?m)^" + re.escape(line) + r"[ \t]*\n")
    text, n = pat.subn("", text)
    if not n:
        warn.append(f"找不到行（all）：{line[:60]}")
    return text


def drop_block(text, header, warn):
    """删除以 header 开头的一整块（{...}），含它上面的注解行。"""
    hits = [m.start() for m in re.finditer(r"(?m)^" + re.escape(header), text)]
    if not hits:
        warn.append(f"找不到块：{header[:60]}")
        return text
    start = hits[0]
    brace = text.find("{", start)
    if brace < 0:
        warn.append(f"块无大括号：{header[:60]}")
        return text
    close = match_brace(text, brace)
    if close < 0:
        warn.append(f"括号不配对：{header[:60]}")
        return text
    _, end = line_bounds(text, close)
    end = len(text) if end >= len(text) else end + 1
    # 向上吃掉紧邻的注解 / KDoc 行
    head = start
    while True:
        lstart, _ = line_bounds(text, head - 1) if head > 0 else (0, 0)
        prev = text[lstart:head].strip()
        if prev.startswith("@") or prev.startswith("*") or prev.startswith("//"):
            head = lstart
        else:
            break
        if head == 0:
            break
    return text[:head] + text[end:]


def unwrap_if_else(text, header, warn):
    """`if (cond) { A } else { B }` → B（整体左移 4 空格）。"""
    hits = [m.start() for m in re.finditer(r"(?m)^[ \t]*" + re.escape(header) + r" \{", text)]
    if len(hits) != 1:
        warn.append(f"if/else 定位失败：{header}")
        return text
    start = hits[0]
    brace1 = text.find("{", start)
    close1 = match_brace(text, brace1)
    if close1 < 0:
        warn.append(f"if 分支括号不配对：{header}")
        return text
    rest = text.find("else", close1)
    if rest < 0 or rest - close1 > 40:
        warn.append(f"找不到 else：{header}")
        return text
    brace2 = text.find("{", rest)
    close2 = match_brace(text, brace2)
    if brace2 < 0 or close2 < 0:
        warn.append(f"else 分支括号不配对：{header}")
        return text
    body = text[brace2 + 1:close2]
    out = []
    for line in body.split("\n"):
        if line.startswith("    "):
            out.append(line[4:])
        else:
            out.append(line)
    body = "\n".join(out)
    if body.startswith("\n"):
        body = body[1:]
    if body.endswith("\n    "):
        body = body[:-5]
    body = body.rstrip("\n")
    if body and not body.endswith("\n"):
        body += "\n"
    return text[:start] + body + text[close2 + 1:]


def drop_unused_import(text, dotted, warn):
    """删除 `import dotted`（可带 `as X`），前提是该名字在正文里已无引用。"""
    pat = re.compile(r"(?m)^import " + re.escape(dotted) + r"(?: as (\w+))?[ \t]*$")
    m = pat.search(text)
    if not m:
        return text, False
    name = m.group(1) or dotted.rsplit(".", 1)[-1]
    body = text[:m.start()] + text[m.end():]
    if re.search(r"\b" + re.escape(name) + r"\b", body):
        warn.append(f"名字仍在用，保留 import：{dotted}")
        return text, False
    return body, True


def apply(path, ops, warn):
    with open(path, encoding="utf-8") as f:
        before = f.read()
    text = before
    for op in ops:
        kind = op[0]
        if kind == "line":
            text = drop_line_exact(text, op[1], warn)
        elif kind == "line_all":
            text = drop_line_all(text, op[1], warn)
        elif kind == "replace":
            if op[1] not in text:
                warn.append(f"找不到片段：{op[1][:60]}")
            else:
                text = text.replace(op[1], op[2], 1)
        elif kind == "block":
            text = drop_block(text, op[1], warn)
        elif kind == "unwrap":
            text = unwrap_if_else(text, op[1], warn)
        elif kind == "import":
            text, done = drop_unused_import(text, op[1], warn)
    if text == before:
        return False
    if deltas(text) != deltas(before):
        warn.append(f"{path} 括号增量不一致，跳过")
        return False
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return True


BOOK_INFO = [
    ("replace",
     "    val scrollBehavior = if (isMiuix) {\n"
     "        MiuixGlassScrollBehavior(MiuixScrollBehavior())\n"
     "    } else {\n"
     "        M3GlassScrollBehavior(TopAppBarDefaults.exitUntilCollapsedScrollBehavior())\n"
     "    }",
     "    val scrollBehavior = M3GlassScrollBehavior(TopAppBarDefaults.exitUntilCollapsedScrollBehavior())"),
    ("line_all", "    val isMiuix = false"),
    ("line", "    val isMochi = false"),
    ("line", "    // The M3 host supplies 4dp inside each slot. Complete the engine's outer margin."),
    ("replace",
     "    val slotEdgePadding = if (isMochi) MochiButtonDefaults.BarHorizontalPadding - 4.dp else 12.dp",
     "    val slotEdgePadding = 12.dp"),
    ("replace",
     "    val collapsedColor = if (isMiuix) {\n"
     "        GlassTopAppBarDefaults.getMiuixAppBarColor()\n"
     "    } else {\n"
     "        GlassTopAppBarDefaults.scrolledContainerColor()\n"
     "    }",
     "    val collapsedColor = GlassTopAppBarDefaults.scrolledContainerColor()"),
    ("line", "        if (isMochi) ProvideMochiScrollBlurProgress { scrollBehavior.collapsedFraction }"),
    ("replace",
     "                    modifier = if (isMochi) {\n"
     "                        Modifier.padding(start = slotEdgePadding)\n"
     "                    } else Modifier,",
     "                    modifier = Modifier,"),
    ("unwrap", "if (isMiuix)"),
    ("import", "io.legado.app.ui.theme.MiuixBlurredTopBar"),
    ("import", "io.legado.app.ui.widget.components.topbar.MiuixGlassScrollBehavior"),
    ("import", "io.legado.app.ui.widget.components.topbar.MiuixNativeTopBar"),
    ("import", "io.legado.app.ui.widget.components.mochi.ProvideMochiScrollBlurProgress"),
    ("import", "ui.feice.mochi.basic.MochiButtonDefaults"),
    ("import", "top.yukonga.miuix.kmp.basic.MiuixScrollBehavior"),
    ("import", "top.yukonga.miuix.kmp.basic.TopAppBar"),
]

GLASS_TOP = [
    ("import", "io.legado.app.ui.theme.MiuixBlurredTopBar"),
    ("import", "io.legado.app.ui.widget.components.coui.AppCouiTopBar"),
    ("import", "io.legado.app.ui.widget.components.mochi.AppMochiTitleBar"),
    ("import", "top.yukonga.miuix.kmp.basic.TopAppBar"),
    ("import", "top.yukonga.miuix.kmp.theme.MiuixTheme"),
]

GLASS_MEDIUM = [
    ("block", "    fun getMiuixAppBarColor(): Color {"),
    ("import", "com.itos.coui.topappbar.CouiTopAppBarDefaults"),
    ("import", "io.legado.app.ui.theme.ComposeEngine"),
    ("import", "io.legado.app.ui.theme.ThemeResolver"),
    ("import", "io.legado.app.ui.theme.MiuixBlurredTopBar"),
    ("import", "io.legado.app.ui.widget.components.coui.AppCouiTopBar"),
    ("import", "io.legado.app.ui.widget.components.coui.CouiGlassScrollBehavior"),
    ("import", "io.legado.app.ui.widget.components.mochi.AppMochiTitleBar"),
    ("import", "top.yukonga.miuix.kmp.basic.MiuixScrollBehavior"),
    ("import", "top.yukonga.miuix.kmp.basic.TopAppBar"),
    ("import", "top.yukonga.miuix.kmp.theme.MiuixTheme"),
]

TRIGGERS = {
    "/ui/book/info/BookInfoScreen.kt": "isMiuix",
    "/ui/widget/components/topbar/GlassTopAppBar.kt": "AppMochiTitleBar",
    "/ui/widget/components/topbar/GlassMediumFlexibleTopAppBar.kt": "getMiuixAppBarColor",
}

DELETE = [
    "ui/widget/components/mochi/MochiTitleBar.kt",
]


def main() -> int:
    warn = []
    changed = []
    targets = [
        ("/ui/book/info/BookInfoScreen.kt", BOOK_INFO),
        ("/ui/widget/components/topbar/GlassTopAppBar.kt", GLASS_TOP),
        ("/ui/widget/components/topbar/GlassMediumFlexibleTopAppBar.kt", GLASS_MEDIUM),
    ]
    for suffix, ops in targets:
        with open(ROOT + suffix, encoding="utf-8") as f:
            if TRIGGERS[suffix] not in f.read():
                # 已收敛，跳过，保证重跑无告警
                continue
        if apply(ROOT + suffix, ops, warn):
            changed.append(suffix.lstrip("/"))
    for rel in DELETE:
        path = os.path.join(ROOT, rel)
        if os.path.exists(path):
            os.remove(path)
            changed.append(rel)
    for w in warn:
        print(f"PRUNE_WARN 9l3: {w}")
    if not changed:
        print("PRUNE_SAME 9l3: 顶栏族已无引擎分支")
        return 0
    print(f"PRUNE_9L3: {len(changed)} 处改动")
    for c in changed:
        print(f"  {c}")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l3): 顶栏族去引擎化，删 MochiTitleBar"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
