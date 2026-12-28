#!/usr/bin/env python3
"""批次 9g：控件 when(composeEngine) 收敛。

把一批组件文件里的语句级 `when (composeEngine) { ... }` 只保留
`ComposeEngine.Material` 分支，其余引擎分支（Oxygen/Miuix/Mochi/Coui）整段删除；
剩下单分支时把 when 壳退化掉；`val composeEngine = ...` 变成死变量时一并删除。

幂等：文件里已无 ComposeEngine 时跳过。
"""
import os
import re
import subprocess
import sys

BASE = "app/src/main/java/io/legado/app"
FILES = [
    "ui/widget/components/IconSwitch.kt",
    "ui/widget/components/checkBox/AppCheckbox.kt",
    "ui/widget/components/button/AppButton.kt",
]

WHEN_START = re.compile(r"^(\s*)when \((?:LegadoTheme\.)?composeEngine\) \{\s*$", re.M)
ENGINE_VAL = re.compile(r"^\s*val composeEngine = LegadoTheme\.composeEngine\s*$")


def match_brace(text, i):
    depth = 0
    j = i
    while j < len(text):
        c = text[j]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    raise RuntimeError("括号不平衡")


def split_branches(body):
    """把 when 体按顶层 '->' 切成 [标签, 代码] 列表。"""
    branches = []
    depth = 0
    start = 0
    j = 0
    while j < len(body):
        c = body[j]
        if c in "({[":
            depth += 1
        elif c in ")}]":
            depth -= 1
        elif c == "-" and j + 1 < len(body) and body[j + 1] == ">" and depth == 0:
            cs = j + 2
            d2 = 0
            k = cs
            nxt = None
            while k < len(body):
                ch = body[k]
                if ch in "({[":
                    d2 += 1
                elif ch in ")}]":
                    d2 -= 1
                elif ch == "-" and k + 1 < len(body) and body[k + 1] == ">" and d2 == 0:
                    ls = body.rfind("\n", 0, k) + 1
                    if ls > cs and body[ls:k].strip():
                        nxt = ls
                    break
                k += 1
            code = body[cs:] if nxt is None else body[cs:nxt]
            branches.append([body[start:j], code])
            if nxt is None:
                break
            start = nxt
            j = nxt
            continue
        j += 1
    return branches


def prune_when(text, log):
    out = []
    pos = 0
    count = 0
    while True:
        m = WHEN_START.search(text, pos)
        if not m:
            break
        brace = text.index("{", m.start())
        end = match_brace(text, brace)
        keep = [b for b in split_branches(text[brace + 1:end])
                if "ComposeEngine.Material" in b[0]]
        if not keep:
            log.append("PRUNE_WARN 9g: 无 Material 分支，跳过一个 when")
            out.append(text[pos:end + 1])
            pos = end + 1
            continue
        indent = m.group(1)
        body = "".join(
            f"{indent}    ComposeEngine.Material ->" + code.rstrip() + "\n"
            for _label, code in keep
        )
        out.append(text[pos:m.start()])
        out.append(f"{indent}when (composeEngine) {{\n{body}{indent}}}")
        pos = end + 1
        count += 1
    out.append(text[pos:])
    return "".join(out), count


def unwrap_single_when(text, log):
    """只剩一个 Material 分支的 when，直接退化为分支体。"""
    total = 0
    while True:
        pos = 0
        done = False
        while True:
            m = WHEN_START.search(text, pos)
            if not m:
                break
            brace = text.index("{", m.start())
            end = match_brace(text, brace)
            branches = split_branches(text[brace + 1:end])
            if len(branches) != 1:
                pos = end + 1
                continue
            code = branches[0][1].strip("\n").strip()
            if code.startswith("{") and code.endswith("}"):
                code = code[1:-1]
            lines = code.split("\n")
            while lines and not lines[0].strip():
                lines.pop(0)
            while lines and not lines[-1].strip():
                lines.pop()
            body_lines = [
                ln[8:] if ln.startswith("        ") else ln.lstrip() if ln.strip() else ""
                for ln in lines
            ]
            text = text[:m.start()] + "\n".join(body_lines) + text[end + 1:]
            total += 1
            done = True
            break
        if not done:
            break
    if total:
        log.append(f"PRUNE_9G unwrap: 单分支 when {total} 处")
    return text


def drop_unused_imports(text):
    lines = text.split("\n")
    out = []
    dropped = 0
    body = "\n".join(ln for ln in lines if not ln.lstrip().startswith("import "))
    for ln in lines:
        s = ln.strip()
        if s.startswith("import "):
            target = s[len("import "):]
            name = target.split(" as ")[-1].strip() if " as " in target else target.split(".")[-1].strip()
            if name and not re.search(r"\b" + re.escape(name) + r"\b", body):
                dropped += 1
                continue
        out.append(ln)
    return "\n".join(out), dropped


def drop_unused_engine_val(text):
    lines = text.split("\n")
    val_lines = [i for i, ln in enumerate(lines) if ENGINE_VAL.match(ln)]
    if not val_lines:
        return text, 0
    drop = set(val_lines)
    remaining = [
        ln for i, ln in enumerate(lines)
        if i not in drop and not ln.lstrip().startswith("import ")
    ]
    if sum(ln.count("composeEngine") for ln in remaining) > 0:
        return text, 0
    return "\n".join(ln for i, ln in enumerate(lines) if i not in drop), len(val_lines)


def main() -> int:
    log = []
    changed = []
    for rel in FILES:
        path = os.path.join(BASE, rel)
        if not os.path.exists(path):
            log.append(f"PRUNE_WARN 9g: 缺文件 {rel}")
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if "ComposeEngine" not in text:
            log.append(f"PRUNE_SAME 9g: {rel}")
            continue
        new, n = prune_when(text, log)
        new = unwrap_single_when(new, log)
        new, dropped = drop_unused_engine_val(new)
        new, unused_imports = drop_unused_imports(new)
        if unused_imports:
            log.append(f"PRUNE_9G import: {rel} 清掉 {unused_imports} 条无用 import")
        if n or dropped:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
            changed.append(f"{rel}({n}段" + (f"/{dropped}变量" if dropped else "") + ")")
    for line in log:
        print(line)
    if not changed:
        print("PRUNE_SAME 9g: 控件 when 已收敛")
        return 0
    print("PRUNE_9G: " + ", ".join(changed))
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m",
                    "prune(batch9g): 控件 when(composeEngine) 只留 Material 分支"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
