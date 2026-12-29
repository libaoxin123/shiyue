#!/usr/bin/env python3
"""批次 9l5d：AppChoiceDropdown 只留 M3 单选菜单。

入口 `AppChoiceDropdown` 从 9i 起无条件调用 `MaterialChoice`。同文件里的
`MiuixCompactChoice` / `MiuixIconChoice` / `rememberChoiceEntries` / `MochiChoice` /
`CouiChoice` 五个私有实现再没人调用，整组删除；文件头的引擎说明同步收成 M3 一段。
"""
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
TARGET = APP + "/ui/widget/components/menu/AppChoiceDropdown.kt"

FUNCS = (
    "private fun MiuixCompactChoice(",
    "private fun MiuixIconChoice(",
    "private fun rememberChoiceEntries(",
    "private fun MochiChoice(",
    "private fun CouiChoice(",
)

KDOC_NEW = """/**
 * 单选菜单的统一入口：业务只提供选项、当前选中 [selectedId] 与稳定 ID 回调 [onSelect]。
 *
 * [trigger] 是纯展示内容（见 [AppMenuTriggerScope]），由入口包装成唯一可点控件，
 * 并在包装节点上声明 [title] 的文本语义，保证按钮有稳定的无障碍名称。
 *
 * [anchor] 与 [AppActionMenu] 同口径：`Icon`（顶栏 / 工具条图标）由入口提供 `IconButton` 壳，
 * `Row` 形态由 trigger 自己画外观。两者都复用 [RoundDropdownMenu]，容器圆角、容器色
 * 与条目间距和 [AppActionMenu] 一致。[anchor] 为 `Icon` 时 [summary] 无意义。
 */
"""

REPLACEMENTS = (
    ("     * 的操作必须开启，否则 Mochi 的 `InWindowOverlay` 子视图会在测量期间被移除。",
     "     * 的操作必须开启，否则弹层摘除时可能撞上重建。"),
    ("    /** 紧凑图标按钮形态：让 Miuix 也用 [trigger] 而不是渲染整行设置项。 */",
     "    /** 紧凑图标按钮形态：入口只包 [trigger]，不渲染整行设置项。 */"),
    ("     * Miuix 的库 Icon 弹层不支持受控，受控时改走 popup 形态。",
     "     * 受控模式下弹层容器自持开合。"),
)

ENGINE_KEYWORDS = ("Miuix", "miuix", "Coui", "coui", "Mochi", "mochi", "Oxygen", "oxygen")
EXTRA_NAMES = ("Menu", "DropdownDefaults", "DropdownEntry", "DropdownItem", "ThemeResolver")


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


def with_leading(text, i):
    start = line_start(text, i)
    while True:
        prev_end = start - 1
        if prev_end <= 0:
            break
        prev_start = line_start(text, prev_end)
        line = text[prev_start:prev_end].strip()
        if line.startswith(("@", "*", "/**", "*/", "//")) and line:
            start = prev_start
            continue
        break
    return start


def delete_func(text, marker, warn):
    if text.count(marker) != 1:
        warn.append(f"FUN {marker} 命中 {text.count(marker)} 处")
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
        warn.append(f"FUN {marker} 未找到函数体")
        return text
    close = match_brace(text, brace)
    if close < 0:
        warn.append(f"FUN {marker} 大括号不配对")
        return text
    start = with_leading(text, i)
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
    for line in lines:
        if not line.startswith("import "):
            kept.append(line)
            continue
        decl = line[len("import "):].strip()
        name = decl.split(" as ")[-1].strip() if " as " in decl else decl.rsplit(".", 1)[-1]
        engine_pkg = decl.startswith(
            ("top.yukonga.miuix", "com.itos.coui", "ui.feice.mochi", "io.oxygenx")
        )
        if not engine_pkg and not (any(k in name for k in ENGINE_KEYWORDS) or name in EXTRA_NAMES):
            kept.append(line)
            continue
        body = "\n".join(l for l in lines if l != line)
        if used_as_identifier(name, body):
            kept.append(line)
            continue
        removed += 1
    return "\n".join(kept), removed


def main() -> int:
    before = open(TARGET, encoding="utf-8").read()
    if "private fun MiuixCompactChoice(" not in before:
        print("PRUNE_SAME 9l5d: AppChoiceDropdown 已只剩 M3")
        return 0
    warn = []
    text = before
    for marker in FUNCS:
        text = delete_func(text, marker, warn)
    kdoc_start = text.find("/**\n * 单选菜单的统一入口")
    if kdoc_start >= 0:
        kdoc_end = text.find(" */\n", kdoc_start)
        if kdoc_end > 0:
            text = text[:kdoc_start] + KDOC_NEW + text[kdoc_end + 4:]
    while "\n\n\n" in text:
        text = text.replace("\n\n\n", "\n\n")
    text, n = drop_unused_engine_imports(text)
    for old, new in REPLACEMENTS:
        text = text.replace(old, new)
    for w in warn:
        print(f"PRUNE_WARN 9l5d: {w}")
    if any(k in text for k in ("Miuix", "miuix", "Coui", "coui", "Mochi", "mochi")):
        print("PRUNE_WARN 9l5d: 仍有引擎残留，跳过")
        return 1
    if text.count("{") - text.count("}") != before.count("{") - before.count("}"):
        print("PRUNE_WARN 9l5d: 大括号增量不一致，跳过")
        return 1
    open(TARGET, "w", encoding="utf-8").write(text)
    print(f"PRUNE_9L5D: AppChoiceDropdown {len(before.splitlines())} -> {len(text.splitlines())} 行（import -{n}）")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l5d): AppChoiceDropdown 只留 M3 单选"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
