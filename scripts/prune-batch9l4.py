#!/usr/bin/env python3
"""批次 9l4：SelectionBottomBar 与听书胶囊去掉 COUI / Miuix / Mochi 三条死路。

全部改动都是「标记之间整段切除」，不做通用正则折叠：
  - SelectionBottomBar：`if (false) { ... return }` 死块 + 四个无调用方的
    Coui/Miuix 实现整体切除，文件只剩 M3 工具栏；
  - ReadAloudBarCapsule：`false &&` 守卫的 couiSurface、miuixGlass、
    mochiBackdrop 及其 when 分支切除，胶囊只剩 M3 玻璃与纯色底。
"""
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
SEL = APP + "/ui/widget/components/SelectionBottomBar.kt"
CAP = APP + "/ui/book/readaloud/ReadAloudBarCapsule.kt"

ENGINE_KEYWORDS = ("Miuix", "miuix", "Coui", "coui", "Mochi", "mochi")
EXTRA_NAMES = ("ThemeResolver",)

SEL_CUTS = [
    ("    // COUI：走原生胶囊操作栏。", "\nMaterialSelectionBottomBar(", True),
    (
        "/** Miuix 栏的胶囊圆角",
        "@OptIn(ExperimentalMaterial3Api::class, ExperimentalMaterial3ExpressiveApi::class)",
        True,
    ),
]

CAP_CUTS = [
    ("    val couiSurface = if (false &&", "\n    } else null\n", False),
    ("        if (mochiBackdrop != null) {", "        }\n", False),
    ("        miuixGlass -> Modifier.miuixCapsuleGlass(", "        )\n", False),
]

CAP_PAIRS = [
    (
        "    val capsuleShape = if (false) CouiCapsuleShape else ContinuousCapsule",
        "    val capsuleShape = ContinuousCapsule",
    ),
    (
        """    val containerColor = if (false) {
        CouiTheme.colorScheme.surface
    } else if (materialGlass || miuixGlass || mochiBackdrop != null) {
""",
        "    val containerColor = if (materialGlass) {\n",
    ),
]

CAP_DROP_LINES = (
    "val couiBackdrop = LocalCouiFloatingNavigation.current?.backdrop",
    "val miuixGlass = false && isBlurEnabled && LocalMiuixBarBackdrop.current != null",
    "val mochiBackdrop = if (false && isBlurEnabled) LocalMochiBackdrop.current else null",
    "couiSurface != null -> couiSurface",
    "mochiBackdrop != null -> Modifier",
)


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


def collapse(text):
    while "\n\n\n" in text:
        text = text.replace("\n\n\n", "\n\n")
    return text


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
        if " as " in decl:
            name = decl.split(" as ")[-1].strip()
        else:
            name = decl.rsplit(".", 1)[-1]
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
        if text.startswith("/*", i):
            k = text.find("*/", i + 2)
            i = len(text) if k < 0 else k + 2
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


def do_selection(warn):
    text = open(SEL, encoding="utf-8").read()
    before = text
    for i, (start, end, keep) in enumerate(SEL_CUTS):
        text = cut(text, start, end, warn, f"SEL{i}", keep)
    text, n = drop_unused_engine_imports(text)
    return before, collapse(text), n


def do_capsule(warn):
    text = open(CAP, encoding="utf-8").read()
    before = text
    for i, (start, end, keep) in enumerate(CAP_CUTS):
        text = cut(text, start, end, warn, f"CAP{i}", keep)
    for old, new in CAP_PAIRS:
        if old in text:
            text = text.replace(old, new, 1)
    kept = [l for l in text.split("\n") if l.strip() not in CAP_DROP_LINES]
    text, n = drop_unused_engine_imports("\n".join(kept))
    return before, collapse(text), n


def main() -> int:
    if "CouiTheme" not in open(CAP, encoding="utf-8").read():
        print("PRUNE_SAME 9l4: 胶囊族已只剩 M3")
        return 0
    warn = []
    before_sel, after_sel, n_sel = do_selection(warn)
    before_cap, after_cap, n_cap = do_capsule(warn)
    for w in warn:
        print(f"PRUNE_WARN 9l4: {w}")
    if balance(after_sel) != balance(before_sel) or balance(after_cap) != balance(before_cap):
        print("PRUNE_WARN 9l4: 括号增量不一致，跳过")
        return 1
    for tag, text in (("SEL", after_sel), ("CAP", after_cap)):
        if "CouiTheme" in text or "miuixGlass" in text or "couiSurface" in text or "mochiBackdrop" in text:
            print(f"PRUNE_WARN 9l4: {tag} 仍有残留标记，跳过")
            return 1
    open(SEL, "w", encoding="utf-8").write(after_sel)
    open(CAP, "w", encoding="utf-8").write(after_cap)
    print(f"PRUNE_9L4: SelectionBottomBar {len(before_sel.splitlines())} -> {len(after_sel.splitlines())} 行（import -{n_sel}）")
    print(f"PRUNE_9L4: ReadAloudBarCapsule {len(before_cap.splitlines())} -> {len(after_cap.splitlines())} 行（import -{n_cap}）")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l4): 选择栏与听书胶囊去引擎化"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
