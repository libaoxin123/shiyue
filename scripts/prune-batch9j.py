#!/usr/bin/env python3
"""批次 9j：删除 9i 折叠后暴露的常量死分支。

只做三类可证明等价的变换：
  1. `if (COND) A else B` 中 COND 化简为 true/false 时，只保留对应分支；
  2. `val x = true/false` 且 x 在作用域内只用于布尔判断时，用字面量替换并删除声明；
  3. `!false`、`!true`、`false && ...`、`true || ...` 等常量短路。

变换后括号增量必须与原文件一致，否则整文件跳过并告警（保守，宁可少改）。
折叠为裸 null / 无类型实参的空集合会破坏 Kotlin 类型推导，直接跳过。
"""
import os
import re
import subprocess
import sys

ROOT = "app/src/main/java"

KEYWORD_IF = re.compile(r"\bif\s*\(")
VALID_DECL = re.compile(r"^([ \t]*)val\s+(\w+)\s*(?::\s*Boolean\s*)?=\s*(true|false)\s*$")
VALID_DECL_EXPR = re.compile(r"^([ \t]*)val\s+(\w+)\s*(?::\s*Boolean\s*)?=\s*(\S.*?)\s*$")
BARE_GENERIC = re.compile(
    r"^(?:persistentListOf|emptyList|emptySet|emptyMap|mutableStateListOf|listOf|arrayListOf)\(\)$")


def skip_string(text, i):
    """i 指向 '"', 返回字符串结束后的下标。"""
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


def skip_comment(text, i):
    if text.startswith("//", i):
        k = text.find("\n", i)
        return len(text) if k < 0 else k
    if text.startswith("/*", i):
        k = text.find("*/", i + 2)
        return len(text) if k < 0 else k + 2
    return i


def match_delim(text, i, open_ch, close_ch):
    """i 指向 open_ch，返回配对 close_ch 下标（跳过字符串/行注释）。"""
    depth = 0
    j = i
    while j < len(text):
        c = text[j]
        if c == '"':
            j = skip_string(text, j)
            continue
        if text.startswith("//", j) or text.startswith("/*", j):
            j = skip_comment(text, j)
            continue
        if c == open_ch:
            depth += 1
        elif c == close_ch:
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


def line_indent(text, pos):
    ls = text.rfind("\n", 0, pos) + 1
    m = re.match(r"[ \t]*", text[ls:pos])
    return m.group(0)


def stmt_end(text, i):
    """单条语句（非块）结束位置：括号归零后的换行或顶层 else 关键字。"""
    depth = 0
    j = i
    n = len(text)
    while j < n:
        c = text[j]
        if c == '"':
            j = skip_string(text, j)
            continue
        if text.startswith("//", j):
            j = skip_comment(text, j)
            continue
        if c in "([{":
            depth += 1
        elif c in ")]}":
            if depth == 0:
                return j
            depth -= 1
        if depth == 0:
            if text.startswith("\n", j):
                # 行尾是续行符则继续
                prev = text[i:j].rstrip()
                if prev.endswith((",", "+", "&&", "||", "=", "->", "(", ".")):
                    j += 1
                    continue
                nxt = text[j:].lstrip()
                if nxt.startswith((".", "&&", "||", "?:", "+", ")")):
                    j += 1
                    continue
                return j
            if text.startswith("else", j) and (j == 0 or not (text[j - 1].isalnum() or text[j - 1] == "_")):
                after = text[j + 4:j + 5]
                if not (after.isalnum() or after == "_"):
                    return j
        j += 1
    return n


class Branch:
    def __init__(self, kind, start, end, content_start, content_end):
        self.kind = kind          # "block" | "stmt"
        self.start = start        # 分支在 text 中的起点
        self.end = end            # 分支结束（不含）
        self.cs = content_start   # 内容区间
        self.ce = content_end


def parse_branch(text, i):
    j = i
    while j < len(text) and text[j] in " \t":
        j += 1
    if j < len(text) and text[j] == "{":
        end = match_delim(text, j, "{", "}")
        if end < 0:
            return None
        return Branch("block", j, end + 1, j + 1, end)
    end = stmt_end(text, j)
    return Branch("stmt", j, end, j, end)


def parse_if(text, i):
    """i 指向 if 关键字。返回 (cond, then_branch, else_branch_or_None, end_pos)。"""
    paren = text.index("(", i)
    close = match_delim(text, paren, "(", ")")
    if close < 0:
        return None
    cond = text[paren + 1:close]
    tb = parse_branch(text, close + 1)
    if tb is None:
        return None
    k = tb.end
    while k < len(text) and text[k] in " \t\n":
        k += 1
    else_branch = None
    end = tb.end
    if text.startswith("else", k) and not (k > 0 and (text[k - 1].isalnum() or text[k - 1] == "_")):
        after = text[k + 4:k + 5]
        if not (after.isalnum() or after == "_"):
            m = re.match(r"\s*", text[k + 4:])
            e_start = k + 4 + len(m.group(0))
            nested = None
            if text.startswith("if", e_start) and not (
                    text[e_start + 2:e_start + 3].isalnum() or text[e_start + 2] == "_"):
                nested = parse_if(text, e_start)
            if nested is not None:
                else_branch = Branch("if", e_start, nested[3], e_start, nested[3])
                end = nested[3]
            else:
                eb = parse_branch(text, e_start)
                if eb is not None:
                    else_branch = eb
                    end = eb.end
    return cond, tb, else_branch, end


# ---------- 布尔常量化简 ----------

UNK = "UNK"


def split_top(expr, sep):
    parts = []
    depth = 0
    start = 0
    i = 0
    while i < len(expr):
        c = expr[i]
        if c == '"':
            i = skip_string(expr, i)
            continue
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif depth == 0 and expr.startswith(sep, i):
            parts.append(expr[start:i])
            i += len(sep)
            start = i
            continue
        i += 1
    parts.append(expr[start:])
    return parts


def simplify(expr):
    """返回 'true' / 'false' / None。"""
    e = expr.strip()
    if not e:
        return None
    parts = split_top(e, "||")
    if len(parts) > 1:
        vals = [simplify(p) for p in parts]
        if "true" in vals:
            return "true"
        if all(v == "false" for v in vals):
            return "false"
        return None
    parts = split_top(e, "&&")
    if len(parts) > 1:
        vals = [simplify(p) for p in parts]
        if "false" in vals:
            return "false"
        if all(v == "true" for v in vals):
            return "true"
        return None
    if e.startswith("!"):
        inner = simplify(e[1:])
        if inner == "true":
            return "false"
        if inner == "false":
            return "true"
        return None
    if e.startswith("(") and match_delim(e, 0, "(", ")") == len(e) - 1:
        return simplify(e[1:-1])
    if e == "true":
        return "true"
    if e == "false":
        return "false"
    return None


def block_content(text, branch, indent):
    lines = text[branch.cs:branch.ce].split("\n")
    out = []
    for ln in lines:
        if ln.startswith(indent + "    "):
            out.append(indent + ln[len(indent) + 4:])
        elif ln.strip() == "":
            out.append("")
        else:
            out.append(indent + ln.lstrip() if ln.startswith(" ") else ln)
    # 去掉首尾空行
    while out and out[0].strip() == "":
        out.pop(0)
    while out and out[-1].strip() == "":
        out.pop()
    return "\n".join(out)


def branch_text(text, branch, indent):
    if branch is None:
        return ""
    if branch.kind == "block":
        return block_content(text, branch, indent)
    return text[branch.cs:branch.ce].strip()


def strip_if_chain(text, log):
    count = 0
    pos = 0
    while True:
        m = KEYWORD_IF.search(text, pos)
        if not m:
            break
        i = m.start()
        parsed = parse_if(text, i)
        if parsed is None:
            pos = i + 3
            continue
        cond, tb, eb, end = parsed
        val = simplify(cond)
        if val is None:
            pos = i + 3
            continue
        indent = line_indent(text, i)
        line_start = text.rfind("\n", 0, i) + 1
        prefix = text[line_start:i]
        if val == "false" and eb is None and re.search(r"=\s*$", prefix):
            # 无 else 的 if 作表达式右值，删除会产生 `val x = ` 语法错误，跳过
            pos = i + 3
            continue
        if val == "true":
            repl = branch_text(text, tb, indent)
        else:
            repl = branch_text(text, eb, indent)
        if prefix.strip() != "":
            # 非行首（如 `val x = if (...)`)：内容首行不加 indent
            repl = repl[len(indent):] if repl.startswith(indent) else repl
        r = repl.strip()
        if r in ("null", "") and prefix.strip() != "":
            # 折叠为裸 null 会让 Kotlin 推导成 Nothing?，下游成员访问全部编译失败，跳过
            pos = i + 3
            continue
        if BARE_GENERIC.match(r):
            # 泛型空集合缺类型实参，无法推导 E，跳过
            pos = i + 3
            continue
        text = text[:i] + repl + text[end:]
        count += 1
        pos = max(0, line_start - 1)
    if count:
        log.append(f"PRUNE_9J if: 消除常量分支 {count} 处")
    return text


def strip_bool_decls(text, log):
    count = 0
    changed = True
    while changed:
        changed = False
        lines = text.split("\n")
        for idx, ln in enumerate(lines):
            m = VALID_DECL.match(ln)
            if m:
                name, lit = m.group(2), m.group(3)
            else:
                me = VALID_DECL_EXPR.match(ln)
                if not me:
                    continue
                name = me.group(2)
                lit = simplify(me.group(3))
                if lit is None:
                    continue
                lit = "true" if lit == "true" else "false"
            # 只处理引擎相关命名（9i 折叠产生的 isMiuix / isCoui / useMochi ...）
            if not re.search(r"(?i)(miuix|mochi|coui|oxygen)", name):
                continue
            decl_start = sum(len(x) + 1 for x in lines[:idx])
            decl_line_end = decl_start + len(ln)
            scope_start = decl_line_end + 1
            # 作用域：从声明处向下，遇到右括号层级回落即结束
            depth = 0
            j = scope_start
            while j < len(text):
                c = text[j]
                if c == '"':
                    j = skip_string(text, j)
                    continue
                if text.startswith("//", j):
                    j = skip_comment(text, j)
                    continue
                if c in "{([":
                    depth += 1
                elif c in "})]":
                    if depth == 0:
                        break
                    depth -= 1
                j += 1
            scope = text[scope_start:j]
            # 作用域内同名变量被重新声明时不动，避免误替换
            if re.search(r"\b(?:val|var)\s+" + re.escape(name) + r"\b", scope):
                continue
            # 检查所有出现是否可安全替换为字面量
            ok = True
            for mm in re.finditer(r"\b" + re.escape(name) + r"\b", scope):
                before = scope[mm.start() - 1] if mm.start() > 0 else ""
                after = scope[mm.end():mm.end() + 4]
                if before in ".:":
                    ok = False
                    break
                if re.match(r"\s*=(?!=)", after):
                    ok = False
                    break
                if re.match(r"\s*(\+|\-|\*|/|%|<|>|@)", after):
                    ok = False
                    break
            if not ok:
                continue
            new_scope = re.sub(r"\b" + re.escape(name) + r"\b", lit, scope)
            text = text[:decl_start] + new_scope + text[j:]
            count += 1
            changed = True
            break
        if changed:
            continue
    if count:
        log.append(f"PRUNE_9J val: 常量布尔局部替换 {count} 处")
    return text


def deltas(text):
    s = re.sub(r"//.*", "", text)
    s = re.sub(r"/\*.*?\*/", "", s, flags=re.S)
    s = re.sub(r'"(?:\\.|[^"\\])*"', '""', s)
    s = re.sub(r"'(?:\\.|[^'\\])*'", "''", s)
    return (s.count("{") - s.count("}"), s.count("(") - s.count(")"))


def process(path):
    with open(path, encoding="utf-8") as f:
        before = f.read()
    if not re.search(r"\b(false|true)\b", before):
        return None
    log = []
    text = before
    for _ in range(6):
        text = strip_if_chain(text, log)
        text = strip_bool_decls(text, log)
        if text == before:
            break
    # 常量短路/取反再跑一次 if 化简
    if text == before:
        return None
    if deltas(text) != deltas(before):
        print(f"PRUNE_WARN 9j: {path} 括号增量不一致，跳过")
        return None
    return text, log


def main() -> int:
    changed = []
    for root, _dirs, files in os.walk(ROOT):
        for fn in sorted(files):
            if not fn.endswith(".kt"):
                continue
            path = os.path.join(root, fn)
            res = process(path)
            if not res:
                continue
            text, log = res
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            changed.append(path)
            for line in log:
                print(f"  {path}: {line}")
    if not changed:
        print("PRUNE_SAME 9j: 无常量死分支")
        return 0
    print(f"PRUNE_9J: {len(changed)} 个文件")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m",
                    "prune(batch9j): 消除折叠后的常量死分支"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
