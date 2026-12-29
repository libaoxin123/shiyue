#!/usr/bin/env python3
"""批次 9l5a：AppModalBottomSheet 只留 M3 面板。

文件里三套实现：Mochi 自绘浮层（`isMochi` 恒 false 的整段分支）、COUI 库面板
（`if (false && ...)` 守卫，含 `CouiAppModalBottomSheet` / `CouiSheetHeader` /
`toCouiSheetButton` 三个函数）、M3 的 `ModalBottomSheet`。删掉前两套与所有
`if (isMochi)` 三元，留下 M3 一条路径；`MochiSheetLayout` 枚举与 `mochiLayout`
参数暂时保留（10 个调用点还在传，留给 9l5b 统一摘除）。
"""
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
TARGET = APP + "/ui/widget/components/modalBottomSheet/AppModalBottomSheet.kt"

COMMENTS = (
    "    // Mochi attaches a sibling ComposeView to the Activity decor. Other windows need their own\n"
    "    // modal host to retain window insets and the local back dispatcher.\n",
    "    // COUI 有自己的面板：表面、材质、遮罩、拖拽与入退场都由库提供，不再套 M3 窗口。\n"
    "    // 引擎解析已经要求 API 34，这里的守卫只是与其余 COUI 调用点同口径。\n",
    "                // COUI 已在上面分流到自己的面板，这里的窗口不再需要 COUI 采样根。\n",
)

LINES = (
    "private val MochiModalTopShape = ContinuousRoundedRectangle(32.dp, 32.dp, 0.dp, 0.dp, MochiContinuity)\n",
    "    val composeEngine = LegadoTheme.composeEngine\n",
    "    val isMochi = false\n",
    "    val inActivityWindow = LocalView.current.rootView === LocalActivity.current?.window?.decorView\n",
)

BLOCKS = (
    "    if (isMochi && !windowPresentation && mochiLayout != MochiSheetLayout.Compatibility",
    "    if (false && ThemeResolver.isCouiSupported()) {\n        CouiAppModalBottomSheet(",
)

FUNCS = (
    "private fun MiuixSheetLocals(",
    "internal fun SheetAction.toCouiSheetButton(",
    "private fun CouiAppModalBottomSheet(",
    "internal fun CouiSheetHeader(",
)

PAIRS = [
    (
        "                shape = if (isMochi) MochiModalTopShape else BottomSheetDefaults.ExpandedShape,",
        "                shape = BottomSheetDefaults.ExpandedShape,",
    ),
    (
        """                dragHandle = {
                    if (isMochi) {
                        Box(
                            Modifier
                                .padding(top = 6.dp, bottom = 13.dp)
                                .size(width = 36.dp, height = 5.dp)
                                .background(sheetDragHandleColor.copy(alpha = 0.35f), MochiCapsule)
                        )
                    } else {
                        BottomSheetDefaults.DragHandle(color = sheetDragHandleColor)
                    }
                },""",
        """                dragHandle = {
                    BottomSheetDefaults.DragHandle(color = sheetDragHandleColor)
                },""",
    ),
    (
        """                                    style = if (isMochi) MochiTheme.textStyles.navTitle
                                        else LegadoTheme.typography.titleMediumEmphasized,""",
        "                                    style = LegadoTheme.typography.titleMediumEmphasized,",
    ),
    (
        """        if (false && ThemeResolver.isCouiSupported()) {
            // COUI 按钮沿用库的尺寸。
            CouiSheetActionButton(action.toCouiSheetButton(onClick))
        } else if (action.compact) {""",
        "        if (action.compact) {",
    ),
]

ENGINE_KEYWORDS = ("Miuix", "miuix", "Coui", "coui", "Mochi", "mochi", "Oxygen", "oxygen")
EXTRA_NAMES = (
    "ProvidePopupThemeOverride", "ContinuousRoundedRectangle", "ThemeResolver",
    "LocalAppGlassOverlay", "declarativeSheetHeader", "BottomSheet",
)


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
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


def line_start(text, i):
    k = text.rfind("\n", 0, i)
    return 0 if k < 0 else k + 1


def with_leading_comments(text, i, warn, tag):
    """把紧贴函数/分支上方的 KDoc、注解与 // 注释一起纳入删除范围。"""
    start = line_start(text, i)
    while True:
        prev_end = start - 1
        if prev_end <= 0:
            break
        prev_start = line_start(text, prev_end)
        line = text[prev_start:prev_end].strip()
        if line.startswith("@"):
            start = prev_start
            continue
        if line.startswith(("*", "/**", "*/", "//")) and line:
            start = prev_start
            continue
        break
    if start != line_start(text, i):
        head = text[start:line_start(text, i)]
        if "*/" not in head and "//" not in head and "@" not in head:
            warn.append(f"{tag} 上方注释不完整，未纳入")
            return line_start(text, i)
    return start


def delete_block(text, marker, warn, tag, include_comments=True):
    if text.count(marker) != 1:
        warn.append(f"{tag} 命中 {text.count(marker)} 处")
        return text
    i = text.find(marker)
    depth = 0
    j = i
    brace = -1
    while j < len(text):
        c = text[j]
        if c == '"':
            j = skip_string(text, j)
            continue
        if text.startswith("//", j):
            k = text.find("\n", j)
            j = len(text) if k < 0 else k
            continue
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
        elif c == "{" and depth == 0:
            brace = j
            break
        j += 1
    if brace < 0:
        warn.append(f"{tag} 未找到函数体")
        return text
    close = match_brace(text, brace)
    if close < 0:
        warn.append(f"{tag} 大括号不配对")
        return text
    start = with_leading_comments(text, i, warn, tag) if include_comments else line_start(text, i)
    end = close + 1
    while end < len(text) and text[end] == "\n":
        end += 1
    return text[:start] + text[end:]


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
    kept, removed = [], 0
    body_all = "\n".join(lines)
    for line in lines:
        if not line.startswith("import "):
            kept.append(line)
            continue
        decl = line[len("import "):].strip()
        name = decl.split(" as ")[-1].strip() if " as " in decl else decl.rsplit(".", 1)[-1]
        if not (any(k in name for k in ENGINE_KEYWORDS) or name in EXTRA_NAMES):
            kept.append(line)
            continue
        body = "\n".join(l for l in lines if l != line) or body_all
        if used_as_identifier(name, body):
            kept.append(line)
            continue
        removed += 1
    return "\n".join(kept), removed


def main() -> int:
    before = open(TARGET, encoding="utf-8").read()
    if "val isMochi = false" not in before:
        print("PRUNE_SAME 9l5a: AppModalBottomSheet 已只剩 M3")
        return 0
    warn = []
    text = before
    for line in LINES:
        if line in text:
            text = text.replace(line, "", 1)
        else:
            warn.append(f"行未命中：{line.strip()[:40]}")
    for c in COMMENTS:
        if c in text:
            text = text.replace(c, "", 1)
        else:
            warn.append(f"注释未命中：{c.strip().splitlines()[0][:40]}")
    for marker in BLOCKS:
        text = delete_block(text, marker, warn, "BLOCK", include_comments=False)
    for marker in FUNCS:
        text = delete_block(text, marker, warn, "FUN")
    for old, new in PAIRS:
        if old in text:
            text = text.replace(old, new, 1)
        else:
            warn.append(f"替换缺失：{old.strip().splitlines()[0][:44]}")
    while "\n\n\n" in text:
        text = text.replace("\n\n\n", "\n\n")
    text, n = drop_unused_engine_imports(text)
    for w in warn:
        print(f"PRUNE_WARN 9l5a: {w}")
    for k in ("isMochi", "CouiAppModalBottomSheet", "CouiSheetHeader", "toCouiSheetButton",
              "MiuixSheetLocals", "MochiModalTopShape", "MochiCapsule", "CouiTheme",
              "LocalMochiBackdrop", "LocalMiuixBarBackdrop"):
        if k in text:
            print(f"PRUNE_WARN 9l5a: 仍有残留 {k}，跳过")
            return 1
    if text.count("{") - text.count("}") != before.count("{") - before.count("}"):
        print("PRUNE_WARN 9l5a: 大括号增量不一致，跳过")
        return 1
    open(TARGET, "w", encoding="utf-8").write(text)
    print(f"PRUNE_9L5A: AppModalBottomSheet {len(before.splitlines())} -> {len(text.splitlines())} 行（import -{n}）")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l5a): AppModalBottomSheet 只留 M3 面板"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
