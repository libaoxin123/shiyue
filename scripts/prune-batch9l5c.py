#!/usr/bin/env python3
"""批次 9l5c：AppActionMenu 只留 M3 命令菜单。

入口 `AppActionMenu` 从 9i 起就无条件调用 `LegacyActions`（纯 M3 `RoundDropdownMenu`）。
同文件里还留着五套没人调用的私有实现：`MochiActions`、`CouiActions`、
`MiuixRowActions`、`MiuixActions`、`MiuixGlassActions`，以及两个 Miuix 弹层数据转换
（`toMiuixEntries` / `toMiuixItem`）。整组删掉即可，入口签名与行为不变。
"""
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
TARGET = APP + "/ui/widget/components/menu/AppActionMenu.kt"

FUNCS = (
    "private fun MochiActions(",
    "private fun CouiActions(",
    "private fun MiuixRowActions(",
    "private fun MiuixActions(",
    "private fun MiuixGlassActions(",
    "private fun List<AppActionGroup>.toMiuixEntries(",
    "private fun AppAction.toMiuixItem(",
)

KDOC_NEW = """/**
 * 命令菜单的统一入口：业务提供分组/命令与稳定 ID 回调 [onAction]。
 *
 * [trigger] 是纯展示内容（见 [AppMenuTriggerScope]），由入口包装成唯一可点控件。
 * 按钮那层壳按 [AppMenuAnchor] 分：`Icon`（顶栏）穿 [TopBarActionSurface]，与同排按钮同款
 * 容器底色与合并态；`Row`（设置行 / 自绘整行）只包 `Box(clickable)`，外观由 trigger 自己画。
 * Material 复用 [RoundDropdownMenu] + [RoundDropdownMenuItem] 的既有外观；该组件只有
 * `isSelected`，故 `checked` 与 `selected` 一样降级为高亮 + `semantics.selected`，不静默丢勾选态。
 *
 * 分段线口径：产品允许分组标题不保留文字，[AppAction.dividerBefore]、
 * [AppAction.groupTitleBefore] 与 [AppActionGroup.title] 由 [dividerBeforeAt] 统一降级为
 * 纯分段线，不渲染标题文本；多 group 时第 2 组起自动补线。
 * Material 无级联能力，子菜单显式平铺为普通项，不静默丢子项 ID。
 *
 * [embeddedExpanded] 非 `null` 时进入受控弹层模式：只渲染弹层，不渲染 trigger 包装，
 * 开合由调用方经 [onDismissRequest] 收口；锚点取调用方放置本组件的容器矩形，因此该容器必须有尺寸，
 * 且容器上不能再叠加任何可命中节点（会挡掉触发按钮的点击）。
 * 与 [AppChoiceDropdown] 的同名参数同语义，用于「展开态要驱动页面其它行为」的菜单。
 */
"""

ENGINE_KEYWORDS = ("Miuix", "miuix", "Coui", "coui", "Mochi", "mochi", "Oxygen", "oxygen")
EXTRA_NAMES = ("Menu", "DropdownDefaults", "DropdownEntry", "DropdownItem", "GlassTopAppBarDefaults")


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
    if "private fun MiuixActions(" not in before:
        print("PRUNE_SAME 9l5c: AppActionMenu 已只剩 M3")
        return 0
    warn = []
    text = before
    for marker in FUNCS:
        text = delete_func(text, marker, warn)
    kdoc_start = text.find("/**\n * 命令菜单的统一入口")
    if kdoc_start >= 0:
        kdoc_end = text.find(" */\n", kdoc_start)
        if kdoc_end > 0:
            text = text[:kdoc_start] + KDOC_NEW + text[kdoc_end + 4:]
    while "\n\n\n" in text:
        text = text.replace("\n\n\n", "\n\n")
    text, n = drop_unused_engine_imports(text)
    text = text.replace(
        "Miuix 的库 `Icon*DropdownMenu` 自持 `expanded`，受控时改走 [MiuixRowActions] 的 popup 形态。",
        "受控弹层由调用方持有开合状态。",
    )
    for w in warn:
        print(f"PRUNE_WARN 9l5c: {w}")
    if any(k in text for k in ("Miuix", "miuix", "Coui", "coui", "Mochi", "mochi",
                               "toMiuixEntries", "MiuixActions")):
        print("PRUNE_WARN 9l5c: 仍有引擎残留，跳过")
        return 1
    if text.count("{") - text.count("}") != before.count("{") - before.count("}"):
        print("PRUNE_WARN 9l5c: 大括号增量不一致，跳过")
        return 1
    open(TARGET, "w", encoding="utf-8").write(text)
    print(f"PRUNE_9L5C: AppActionMenu {len(before.splitlines())} -> {len(text.splitlines())} 行（import -{n}）")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l5c): AppActionMenu 只留 M3 菜单"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
