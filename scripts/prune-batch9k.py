#!/usr/bin/env python3
"""批次 9k：UI 引擎枚举收敛为单值 Material，`when` 分支只留 Material 实现。

做法（锚点明确的定点变换，不用通用正则）：
  1. 每个 `when (composeEngine)` / `when (engine)` 里删掉非 Material 的分支，把
     「Material, Mochi, Coui ->」这类合并表头改写成只剩 `ComposeEngine.Material ->`；
  2. `ComposeEngine` 枚举只保留 `Material`。

删分支用大括号配对定位，删完校验每个文件 `{}`/`()` 增量不变，避免吃掉后续代码。
"""
import os
import re
import subprocess
import sys

ROOT = "app/src/main/java/io/legado/app"

ENUM_BODY = """package io.legado.app.ui.theme

/**
 * 拾阅：只保留 Material 3 Expressive 一套组件实现。
 *
 * 上游这里是 material / miuix / mochi / coui / oxygen 五选一的运行时开关；拾阅把候选收敛成
 * 单值，`when` 分支与比较全部只是兼容写法，不再有第二套 UI 的可能。
 */
enum class ComposeEngine {
    Material,
}
"""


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


def find_line(text, header):
    """返回 header 所在行的 (行首, 行尾不含换行)；要求唯一匹配。"""
    hits = [m.start() for m in re.finditer(r"(?m)^" + re.escape(header) + r"[ \t]*$", text)]
    if len(hits) != 1:
        return None
    start = hits[0]
    end = text.find("\n", start)
    return start, len(text) if end < 0 else end


def find_first(text, header):
    m = re.search(r"(?m)^" + re.escape(header) + r"[ \t]*$", text)
    if not m:
        return None
    end = text.find("\n", m.start())
    return m.start(), len(text) if end < 0 else end


def drop_branch_any(text, header, warn):
    """同名分支可能有多处（不同控件各一份），逐块删到没有为止。"""
    for _ in range(16):
        loc = find_first(text, header)
        if loc is None:
            return text
        start, line_end = loc
        brace = text.find("{", start)
        if brace < 0 or brace > line_end + 1:
            warn.append(f"表头没有块：{header}")
            return text
        close = match_brace(text, brace)
        if close < 0:
            warn.append(f"括号不配对：{header}")
            return text
        end = text.find("\n", close)
        text = text[:start] + text[len(text) if end < 0 else end + 1:]
    warn.append(f"分支删不完：{header}")
    return text


def drop_branch(text, header, warn):
    """删除 `HEADER {` 这一整块（到配对 `}` 所在行尾）。"""
    loc = find_line(text, header)
    if loc is None:
        warn.append(f"找不到分支表头：{header}")
        return text
    start, line_end = loc
    brace = text.find("{", start)
    if brace < 0:
        warn.append(f"表头没有块：{header}")
        return text
    close = match_brace(text, brace)
    if close < 0:
        warn.append(f"括号不配对：{header}")
        return text
    end = text.find("\n", close)
    end = len(text) if end < 0 else end + 1
    return text[:start] + text[end:]


def drop_line(text, line, warn):
    loc = find_line(text, line)
    if loc is None:
        warn.append(f"找不到语句：{line}")
        return text
    start, line_end = loc
    end = text.find("\n", line_end)
    end = len(text) if end < 0 else end + 1
    return text[:start] + text[end:]


def rename_line(text, old, new, warn):
    loc = find_line(text, old)
    if loc is None:
        warn.append(f"找不到表头：{old}")
        return text
    start, line_end = loc
    return text[:start] + new + text[line_end:]


EDITS = [
    # (文件, [(操作, 参数...)] )
    ("/base/BaseComposeActivity.kt", [
        ("import_remove", 'import top.yukonga.miuix.kmp.theme.MiuixTheme'),
        ("line", "        ComposeEngine.Miuix -> MiuixTheme.colorScheme.surface"),
        ("rename", "        ComposeEngine.Oxygen, ComposeEngine.Material, ComposeEngine.Mochi, ComposeEngine.Coui ->",
         "        ComposeEngine.Material ->"),
    ]),
    ("/ui/book/search/SearchScreen.kt", [
        ("import_remove", 'import io.legado.app.ui.widget.components.topbar.GlassTopAppBarDefaults'),
        ("branch", "        ComposeEngine.Oxygen, ComposeEngine.Miuix, ComposeEngine.Coui -> {"),
        ("rename", "        ComposeEngine.Material, ComposeEngine.Mochi -> {",
         "        ComposeEngine.Material -> {"),
    ]),
    ("/ui/widget/components/AppTextField.kt", [
        ("import_remove", 'import com.itos.coui.layout.CouiPageDefaults'),
        ("import_remove", 'import io.legado.app.ui.theme.ComposeEngine'),
        ("line", "    ComposeEngine.Coui -> CouiPageDefaults.shape"),
        ("line", "    ComposeEngine.Oxygen -> io.oxygenx.ui.basic.TextFieldDefaults.shape"),
    ]),
    ("/ui/widget/components/GlassDefaults.kt", [
        ("import_remove", 'import io.legado.app.ui.theme.LocalMiuixBarBackdrop'),
        ("import_remove", 'import io.legado.app.ui.theme.LocalMochiScrollBlurProgress'),
        ("line", '            // Miuix 的顶/底栏模糊常开，enableBlur 不影响它。'),
        ("line", "            ComposeEngine.Miuix -> LocalMiuixBarBackdrop.current != null"),
        ("line", "            ComposeEngine.Mochi -> LocalMochiScrollBlurProgress.current != null"),
        ("line", "            ComposeEngine.Oxygen, ComposeEngine.Coui -> false"),
    ]),
    ("/ui/widget/components/SearchBar.kt", [
        ("import_remove", 'import io.oxygenx.theme.OxygenTheme'),
        ("import_remove", 'import io.oxygenx.ui.basic.SearchBar as OxygenSearchBar'),
        ("branch", "        ComposeEngine.Oxygen -> {"),
        ("branch", "        ComposeEngine.Miuix -> {"),
        ("rename", "        ComposeEngine.Material, ComposeEngine.Mochi, ComposeEngine.Coui -> {",
         "        ComposeEngine.Material -> {"),
    ]),
    ("/ui/widget/components/button/ConfirmDismissButtonsRow.kt", [
        ("branch", "            ComposeEngine.Miuix -> {"),
        ("branches", "                ComposeEngine.Miuix -> {"),
        ("all_rename", "            ComposeEngine.Oxygen, ComposeEngine.Material, ComposeEngine.Mochi, ComposeEngine.Coui -> {",
         "            ComposeEngine.Material -> {"),
        ("all_rename", "                ComposeEngine.Oxygen, ComposeEngine.Material, ComposeEngine.Mochi, ComposeEngine.Coui -> {",
         "                ComposeEngine.Material -> {"),
    ]),
    ("/ui/main/MainActivity.kt", [
        ("import_remove", 'import io.legado.app.ui.theme.ComposeEngine'),
        ("raw",
         "        val pagerTopBarActive =\n"
         "            ThemeResolver.resolveComposeEngine(configuration.appShell.composeEngine) ==\n"
         "                ComposeEngine.Oxygen && configuration.appShell.usePagerTopBar\n",
         "        // 横划顶栏是 Oxygen 引擎专属外观，单引擎后恒关闭。\n"
         "        val pagerTopBarActive = false\n"),
    ]),
    ("/ui/widget/components/navigation/AppNavigationBar.kt", [
        ("import_remove", 'import top.yukonga.miuix.kmp.basic.NavigationBarItem as MiuixNavigationBarItem'),
        ("branch", "        ComposeEngine.Miuix -> {"),
        ("rename", "        ComposeEngine.Oxygen, ComposeEngine.Material, ComposeEngine.Mochi, ComposeEngine.Coui -> {",
         "        ComposeEngine.Material -> {"),
    ]),
]


def all_rename(text, old, new):
    return text.replace(old, new)


def main() -> int:
    changed = []

    enum_path = os.path.join(ROOT, "ui/theme/ComposeEngine.kt")
    with open(enum_path, encoding="utf-8") as f:
        if f.read() != ENUM_BODY:
            with open(enum_path, "w", encoding="utf-8") as f:
                f.write(ENUM_BODY)
            changed.append("ui/theme/ComposeEngine.kt")

    for suffix, ops in EDITS:
        path = ROOT + suffix
        with open(path, encoding="utf-8") as f:
            before = f.read()
        if not re.search(r"ComposeEngine\.(Miuix|Mochi|Coui|Oxygen)", before):
            # 已收敛（或只剩 Material），跳过，保证重跑无告警
            continue
        text = before
        warn = []
        for op in ops:
            kind = op[0]
            if kind == "branch":
                for _ in range(8):
                    loc = find_line(text, op[1])
                    if loc is None:
                        break
                    text = drop_branch(text, op[1], warn)
                if find_line(text, op[1]) is not None:
                    warn.append(f"分支删不完：{op[1]}")
            elif kind == "line":
                text = drop_line(text, op[1], warn)
            elif kind == "rename":
                text = rename_line(text, op[1], op[2], warn)
            elif kind == "branches":
                text = drop_branch_any(text, op[1], warn)
            elif kind == "all_rename":
                text = all_rename(text, op[1], op[2])
            elif kind == "import_remove":
                if op[1] + "\n" in text:
                    text = text.replace(op[1] + "\n", "", 1)
                else:
                    warn.append(f"找不到 import：{op[1]}")
            elif kind == "raw":
                if op[1] in text:
                    text = text.replace(op[1], op[2], 1)
                else:
                    warn.append(f"找不到片段：{op[1][:60]}")
        for w in warn:
            print(f"PRUNE_WARN 9k: {path} {w}")
        if text == before:
            continue
        if deltas(text) != deltas(before):
            print(f"PRUNE_WARN 9k: {path} 括号增量不一致，跳过")
            continue
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        changed.append(path[len(ROOT) + 1:])

    if not changed:
        print("PRUNE_SAME 9k: 已是 Material 单实现")
        return 0
    print(f"PRUNE_9K: {len(changed)} 个文件")
    for c in changed:
        print(f"  {c}")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9k): 引擎枚举收敛为单值 Material，when 只留 M3 分支"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
