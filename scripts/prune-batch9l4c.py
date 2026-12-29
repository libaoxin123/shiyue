#!/usr/bin/env python3
"""批次 9l4c：底部浮动导航栏（FloatingBottomBar）去引擎化。

只有 M3 玻璃与纯色底两条路：COUI 胶囊（含 couiNavigationFeedback 交互）、
Miuix 玻璃、Mochi backdrop 三套死代码连同 `isCoui` 常量一起删除。
"""
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
TARGET = APP + "/ui/widget/components/FloatingBottomBar.kt"

ENGINE_KEYWORDS = ("Miuix", "miuix", "Coui", "coui", "Mochi", "mochi")
EXTRA_NAMES = ("ThemeResolver", "ComposeEngine")

PAIRS = [
    (
        """    val interaction = if (isCoui && interactive) {
        val source = remember { MutableInteractionSource() }
        Modifier
            .couiNavigationFeedback(LegadoTheme.isDark, source)
            .selectable(selected, source, indication = null, role = Role.Tab, onClick = onClick)
    } else if (interactive) {""",
        "    val interaction = if (interactive) {",
    ),
    (".clip(if (isCoui) CouiCapsuleShape else ContinuousCapsule)", ".clip(ContinuousCapsule)"),
    (
        "Arrangement.spacedBy(if (isCoui) 2.dp else 1.dp, Alignment.CenterVertically)",
        "Arrangement.spacedBy(1.dp, Alignment.CenterVertically)",
    ),
    (
        "    val capsuleShape = if (isCoui) CouiCapsuleShape else ContinuousCapsule",
        "    val capsuleShape = ContinuousCapsule",
    ),
    ("    val horizontalPadding = if (isCoui) 12.dp else 4.dp", "    val horizontalPadding = 4.dp"),
    (
        "    val barHeight = if (isCoui) lerp(56f, 64f, compactProgress).dp else 64.dp",
        "    val barHeight = 64.dp",
    ),
    (
        """    } else if (false) {
        CouiTheme.colorScheme.surface
    } else if (isBlurEnabled) {""",
        "    } else if (isBlurEnabled) {",
    ),
]

DROP_LINES = (
    "val isCoui = false",
    "val couiNavigation = LocalCouiFloatingNavigation.current",
    "val miuixGlass = false && isBlurEnabled && LocalMiuixBarBackdrop.current != null",
    "val mochiBackdrop = if (false && isBlurEnabled) LocalMochiBackdrop.current else null",
    "isCoui -> Color.Transparent",
    "mochiBackdrop != null -> Modifier",
    ".then(if (isCoui) Modifier.selectableGroup() else Modifier)",
)

CUTS = [
    (
        "                        false && isBlurEnabled && couiNavigation != null &&",
        "                        materialBackdrop != null -> Modifier.drawBackdrop(",
        True,
    ),
    (
        "                        miuixGlass -> Modifier.miuixCapsuleGlass(",
        "                        )\n",
        False,
    ),
    ("            if (mochiBackdrop != null) {", "            }\n", False),
]


def cut(text, start, end, warn, tag, keep_end=True):
    i = text.find(start)
    if i < 0:
        warn.append(f"{tag} 起点缺失：{start[:40]}")
        return text
    j = text.find(end, i + len(start))
    if j < 0:
        warn.append(f"{tag} 终点缺失：{end[:40]}")
        return text
    return text[:i] + text[j:] if keep_end else text[:i] + text[j + len(end):]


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
    if "isCoui" not in before and "miuixGlass" not in before:
        print("PRUNE_SAME 9l4c: 底栏只剩 M3")
        return 0
    warn = []
    text = before
    for old, new in PAIRS:
        if old in text:
            text = text.replace(old, new, 1)
        else:
            warn.append(f"替换缺失：{old.strip().splitlines()[0][:44]}")
    for start, end, keep in CUTS:
        text = cut(text, start, end, warn, "CUT", keep)
    kept = [l for l in text.split("\n") if l.strip().strip(",") not in DROP_LINES]
    text = "\n".join(kept)
    while "\n\n\n" in text:
        text = text.replace("\n\n\n", "\n\n")
    text, n = drop_unused_engine_imports(text)
    for w in warn:
        print(f"PRUNE_WARN 9l4c: {w}")
    if balance(text) != balance(before):
        print("PRUNE_WARN 9l4c: 括号增量不一致，跳过")
        return 1
    for k in ("isCoui", "miuixGlass", "mochiBackdrop", "couiNavigation", "CouiTheme"):
        if k in text:
            print(f"PRUNE_WARN 9l4c: 仍有残留 {k}，跳过")
            return 1
    open(TARGET, "w", encoding="utf-8").write(text)
    print(f"PRUNE_9L4C: FloatingBottomBar {len(before.splitlines())} -> {len(text.splitlines())} 行（import -{n}）")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l4c): 浮动底栏只留 M3 玻璃"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
