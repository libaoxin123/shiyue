#!/usr/bin/env python3
"""批次 9l2：删除控件层最后两处 Coui 实现分支，并删掉对应组件文件。

- AppTextField：两处 `if (false) { AppCouiTextField(...) ; return }` 整块删除
- SearchBar：`if (false && isCouiSearchMaterialAvailable) { AppCouiSearchBar(...) ; return }` 整块删除
- 删文件：coui/AppCouiTextField.kt、coui/AppCouiSearchBar.kt

整块删除用大括号配对定位，并校验 `{}`/`()` 增量不变。
"""
import os
import re
import subprocess
import sys

ROOT = "app/src/main/java/io/legado/app"

TARGETS = [
    ("/ui/widget/components/AppTextField.kt", "AppCouiTextField"),
    ("/ui/widget/components/SearchBar.kt", "AppCouiSearchBar"),
]

DELETE = [
    "ui/widget/components/coui/AppCouiTextField.kt",
    "ui/widget/components/coui/AppCouiSearchBar.kt",
]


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


def drop_if_block(text, marker):
    """删除包含 marker 的 `if (...)` 整块（到配对 `}` 行尾，含其后的空行）。"""
    pos = 0
    while True:
        m = re.search(r"(?m)^[ \t]*if \(", text[pos:])
        if not m:
            return text, 0
        start = pos + m.start()
        line_end = text.find("\n", start)
        brace = text.find("{", start)
        if brace < 0 or brace > line_end:
            pos = line_end
            continue
        close = match_brace(text, brace)
        if close < 0:
            return text, 0
        if marker in text[brace:close]:
            end = text.find("\n", close)
            end = len(text) if end < 0 else end + 1
            # 顺带吃掉紧随的一个空行
            if text.startswith("\n", end):
                end += 1
            text = text[:start] + text[end:]
            return text, 1
        pos = text.find("\n", close) + 1


def main() -> int:
    changed = []
    for suffix, marker in TARGETS:
        path = ROOT + suffix
        with open(path, encoding="utf-8") as f:
            before = f.read()
        if marker not in before:
            continue
        text = before
        removed = 0
        for _ in range(8):
            text, n = drop_if_block(text, marker)
            removed += n
            if not n:
                break
        print(f"PRUNE_9L2: {suffix} 删除 {removed} 处 {marker} 死分支")
        # 顺带去掉对应的 import（含 isCouiSearchMaterialAvailable 这类配套符号）
        text = re.sub(
            r"(?m)^import [^\n]*\.(?:AppCouiTextField|AppCouiSearchBar|isCouiSearchMaterialAvailable)\n",
            "",
            text,
        )
        if marker in text:
            print(f"PRUNE_WARN 9l2: {suffix} 仍残留 {marker}，跳过")
            continue
        if deltas(text) != deltas(before):
            print(f"PRUNE_WARN 9l2: {suffix} 括号增量不一致，跳过")
            continue
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        changed.append(suffix.lstrip("/"))

    for rel in DELETE:
        path = os.path.join(ROOT, rel)
        if os.path.exists(path):
            os.remove(path)
            changed.append(rel)

    if not changed:
        print("PRUNE_SAME 9l2: Coui 控件分支已清空")
        return 0
    print(f"PRUNE_9L2: 共 {len(changed)} 处改动")
    for c in changed:
        print(f"  {c}")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l2): 删除 Coui 输入框/搜索框死分支与组件"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
