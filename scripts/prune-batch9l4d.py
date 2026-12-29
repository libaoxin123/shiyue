#!/usr/bin/env python3
"""批次 9l4d：MainScreen 去引擎化（Mochi 导航栏、COUI 底栏导航、Miuix 玻璃导航）。

做法：先删三个恒 false 的开关和五段死数据，再把 `if (isMochi) A else { B }`
这类分支「解包」——去掉条件头与 else 的括号，只留下 B 并整体左移 4 空格。
"""
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
TARGET = APP + "/ui/main/MainScreen.kt"

ENGINE_KEYWORDS = ("Miuix", "miuix", "Coui", "coui", "Mochi", "mochi")
EXTRA_NAMES = ()

DROP_LINES = (
    "val isCoui = false",
    "val isMochi = false",
)

CUTS = [
    ("    val useMiuixGlassNavigation = false && useLiquidGlass &&\n        themeSettings.useHyperOs4Components\n", ""),
    ("    val mochiPageBackdrop = if (isMochi && useLiquidGlass) rememberMochiBackdrop(LegadoTheme.colorScheme.background) else null\n", ""),
    ("    val couiNavigation = if (isCoui && useLiquidGlass &&", "\n    } else null\n"),
    ("    val miuixPageBackdrop = if (false && useLiquidGlass) {", "\n    } else null\n"),
    ("    val mochiTabs = if (isMochi) {", "        persistentListOf()\n    }\n"),
    ("    val onMochiTabSelect: (Int) -> Unit = { index ->", "    }\n"),
    (
        "                            if (isMochi && !playbackControlsExpanded && expansion <= 0f) {",
        "CHAIN:                            } else |FloatingBottomBar(",
    ),
]

STMTS = [
    ("y = if (isCoui && readAloudCapsuleShown) {", "} else 0,", "y = 0,"),
]

UNWRAPS = [
    ("                    if (isMochi) AppMochiNavigationBar(", ") else {"),
    (
        "                    CompositionLocalProvider(\n                        LocalMochiBackdrop provides mochiPageBackdrop,",
        ") {",
    ),
]

PAIRS = [
    (
        """                    modifier = Modifier.mochiBackdropSource(mochiPageBackdrop).then(
                        when {
                            floatingBarBackdrop != null -> Modifier.layerBackdrop(floatingBarBackdrop)
                            miuixPageBackdrop != null -> Modifier.miuixLayerBackdrop(miuixPageBackdrop)
                            couiNavigation != null -> Modifier.couiBackdrop(couiNavigation.backdrop)
                            else -> Modifier
                        },
                    ),""",
        """                    modifier = if (floatingBarBackdrop != null) {
                        Modifier.layerBackdrop(floatingBarBackdrop)
                    } else Modifier,""",
    ),
]


MORE_PAIRS = [
    (
        """                            val normalNavigationWidth = (if (isCoui) {
                                78.dp * destinations.size + 16.dp
                            } else {
                                MainNavigationTabMinWidth * destinations.size + 8.dp
                            }).coerceAtMost(navigationAvailableWidth)""",
        """                            val normalNavigationWidth =
                                (MainNavigationTabMinWidth * destinations.size + 8.dp)
                                    .coerceAtMost(navigationAvailableWidth)""",
    ),
    (
        """                                    val tint = if (isCoui) {
                                        (if (LegadoTheme.isDark) Color.White else Color.Black)
                                            .copy(alpha = if (selected) 230f / 255f else 184f / 255f)
                                    } else Color.Unspecified""",
        "                                    val tint = Color.Unspecified",
    ),
    (
        "minWidth = if (isCoui) 48.dp else MainNavigationTabMinWidth",
        "minWidth = MainNavigationTabMinWidth",
    ),
    ("useCouiIcons = isCoui,", "useCouiIcons = false,"),
    (
        """                                                style = if (isCoui) LegadoTheme.typography.labelSmall.copy(
                                                    fontSize = 10.sp,
                                                    lineHeight = 12.sp,
                                                    fontWeight = FontWeight.Medium,
                                                ) else LegadoTheme.typography.labelSmall,""",
        "                                                style = LegadoTheme.typography.labelSmall,",
    ),
]


def skip_string(text, i):
    j = i + 1
    while j < len(text):
        if text[j] == "\\":
            j += 2
            continue
        if text[j] == '"':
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


def dedent(body, step=4):
    out = []
    for line in body.split("\n"):
        if line.startswith(" " * step):
            line = line[step:]
        out.append(line if line.strip() else "")
    return "\n".join(out)


def cut(text, start, end, warn, tag):
    if end.startswith("CHAIN:"):
        marker, follower = end[len("CHAIN:"):].split("|", 1)
        i = text.find(start)
        if i < 0 or text.count(start) != 1:
            warn.append(f"{tag} 链起点 {text.count(start)} 处：{start[:40]}")
            return text
        pos = i + len(start)
        while True:
            j = text.find(marker, pos)
            if j < 0:
                warn.append(f"{tag} 链终点缺失：{marker[:30]}")
                return text
            if text[j + len(marker):].startswith(follower):
                indent = marker[:marker.rindex("}")]
                return text[:i] + indent + text[j + len(marker):]
            pos = j + len(marker)
    if text.count(start) != 1:
        warn.append(f"{tag} 起点 {text.count(start)} 处：{start[:40]}")
        return text
    i = text.find(start)
    if end == "":
        return text[:i] + text[i + len(start):]
    j = text.find(end, i + len(start))
    if j < 0:
        warn.append(f"{tag} 终点缺失：{end[:40]}")
        return text
    return text[:i] + text[j + len(end):]


def unwrap(text, start, open_tok, warn, tag):
    if text.count(start) != 1:
        warn.append(f"{tag} 起点 {text.count(start)} 处：{start[:40]}")
        return text
    i = text.find(start)
    k = text.find(open_tok, i + len(start))
    if k < 0:
        warn.append(f"{tag} 未找到 {open_tok}：{start[:40]}")
        return text
    brace = text.find("{", k)
    close = match_brace(text, brace)
    if close < 0:
        warn.append(f"{tag} 括号不配对：{start[:40]}")
        return text
    return text[:i] + dedent(text[brace + 1:close]) + text[close + 1:]


def used_as_identifier(name, body):
    i = body.find(name)
    while i >= 0:
        before = body[i - 1] if i else " "
        tail = i + len(name)
        after = body[tail] if tail < len(body) else " "
        if not (before.isalnum() or before == "_") and not (after.isalnum() or after == "_"):
            return True
        i = body.find(name, i + 1)
    return False


def drop_unused_engine_imports(text):
    lines = text.split("\n")
    removed = 0
    for idx, line in enumerate(list(lines)):
        if not line.startswith("import "):
            continue
        decl = line[len("import "):].strip()
        name = decl.split(" as ")[-1].strip() if " as " in decl else decl.rsplit(".", 1)[-1]
        if not (any(k in name for k in ENGINE_KEYWORDS) or name in EXTRA_NAMES):
            continue
        body = "\n".join(l for l in lines if l is not None and l != line)
        if used_as_identifier(name, body):
            continue
        lines[idx] = None
        removed += 1
    return "\n".join(l for l in lines if l is not None), removed


def balance(text):
    braces = parens = 0
    i = 0
    while i < len(text):
        c = text[i]
        if text.startswith("//", i):
            k = text.find("\n", i)
            i = len(text) if k < 0 else k
            continue
        if c == '"':
            i += 1
            while i < len(text):
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == '"':
                    break
                i += 1
            i += 1
            continue
        if c == "{":
            braces += 1
        elif c == "}":
            braces -= 1
        elif c == "(":
            parens += 1
        elif c == ")":
            parens -= 1
        i += 1
    return (braces, parens)


def main() -> int:
    before = open(TARGET, encoding="utf-8").read()
    if "val isMochi = false" not in before:
        print("PRUNE_SAME 9l4d: MainScreen 已只剩 M3")
        return 0
    warn = []
    text = before
    for start, end in CUTS:
        text = cut(text, start, end, warn, "CUT")
    for start, end, repl in STMTS:
        if text.count(start) != 1:
            warn.append(f"STMT {text.count(start)} 处：{start[:40]}")
            continue
        i = text.find(start)
        lstart = text.rfind("\n", 0, i) + 1
        j = text.find(end, i + len(start))
        lend = text.find("\n", j)
        text = text[:lstart] + " " * (i - lstart) + repl + text[lend:]
    for old, new in MORE_PAIRS:
        if old in text:
            text = text.replace(old, new, 1)
        else:
            warn.append(f"替换缺失2：{old.strip().splitlines()[0][:44]}")
    for old, new in PAIRS:
        if old in text:
            text = text.replace(old, new, 1)
        else:
            warn.append(f"替换缺失：{old.strip().splitlines()[0][:44]}")
    for start, open_tok in UNWRAPS:
        text = unwrap(text, start, open_tok, warn, "UNWRAP")
    kept = [l for l in text.split("\n") if l.strip() not in DROP_LINES]
    text = "\n".join(kept)
    while "\n\n\n" in text:
        text = text.replace("\n\n\n", "\n\n")
    text, n = drop_unused_engine_imports(text)
    for w in warn:
        print(f"PRUNE_WARN 9l4d: {w}")
    if balance(text) != balance(before):
        print("PRUNE_WARN 9l4d: 括号增量不一致，跳过")
        return 1
    for k in ("isMochi", "isCoui", "mochiTabs", "onMochiTabSelect", "mochiPageBackdrop",
              "miuixPageBackdrop", "couiNavigation", "useMiuixGlassNavigation"):
        if k in text:
            print(f"PRUNE_WARN 9l4d: 仍有残留 {k}，跳过")
            return 1
    open(TARGET, "w", encoding="utf-8").write(text)
    print(f"PRUNE_9L4D: MainScreen {len(before.splitlines())} -> {len(text.splitlines())} 行（import -{n}）")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l4d): MainScreen 去 Mochi/COUI/Miuix 导航分支"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
