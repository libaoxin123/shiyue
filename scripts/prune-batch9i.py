#!/usr/bin/env python3
"""批次 9i：把恒定的引擎等值判断折叠为布尔字面量。"""
import os
import re
import subprocess
import sys

ROOT = "app/src/main/java"
NON_MATERIAL = r"(?:Miuix|Mochi|Coui|Oxygen)"

PATTERNS = [
    re.compile(
        rf"(?:LegadoTheme\.)?composeEngine\s*(?P<op>==|!=)\s*"
        rf"(?:io\.legado\.app\.ui\.theme\.)?ComposeEngine\.{NON_MATERIAL}\b"
    ),
    re.compile(
        rf"(?:io\.legado\.app\.ui\.theme\.)?ComposeEngine\.{NON_MATERIAL}\s*(?P<op>==|!=)\s*"
        rf"(?:LegadoTheme\.)?composeEngine\b"
    ),
    re.compile(
        rf"\bengine\s*(?P<op>==|!=)\s*"
        rf"(?:io\.legado\.app\.ui\.theme\.)?ComposeEngine\.{NON_MATERIAL}\b"
    ),
]

ENGINE_IMPORT = re.compile(r"ComposeEngine|miuix|mochi|coui|oxygenx|itos|feice|yukonga", re.I)
KEEP_NAMES = {"getValue", "setValue", "provideDelegate"}


def fold(text):
    count = 0
    for pat in PATTERNS:
        def repl(m):
            nonlocal count
            count += 1
            return "false" if m.group("op") == "==" else "true"
        text = pat.sub(repl, text)
    return text, count


def cleanup_imports(text):
    lines = text.split("\n")
    body = "\n".join(ln for ln in lines if not ln.lstrip().startswith("import "))
    out = []
    dropped = 0
    for ln in lines:
        s = ln.strip()
        if s.startswith("import "):
            target = s[len("import "):]
            if not ENGINE_IMPORT.search(target):
                out.append(ln)
                continue
            name = (target.split(" as ")[-1].strip() if " as " in target
                    else target.split(".")[-1].strip())
            if name in KEEP_NAMES or (name and re.search(r"\b" + re.escape(name) + r"\b", body)):
                out.append(ln)
                continue
            dropped += 1
            continue
        out.append(ln)
    return "\n".join(out), dropped


def deltas(text):
    s = re.sub(r"//.*", "", text)
    s = re.sub(r"/\*.*?\*/", "", s, flags=re.S)
    s = re.sub(r'"(?:\\.|[^"\\])*"', '""', s)
    s = re.sub(r"'(?:\\.|[^'\\])*'", "''", s)
    return (s.count("{") - s.count("}"), s.count("(") - s.count(")"))


def balanced(text, before):
    return deltas(text) == deltas(before)


def main() -> int:
    changed = []
    total = 0
    for root, _dirs, files in os.walk(ROOT):
        for fn in sorted(files):
            if not fn.endswith(".kt"):
                continue
            path = os.path.join(root, fn)
            with open(path, encoding="utf-8") as f:
                text = f.read()
            if "ComposeEngine" not in text:
                continue
            new, n = fold(text)
            if not n:
                continue
            new, dropped = cleanup_imports(new)
            if not balanced(new, text):
                print(f"PRUNE_WARN 9i: {path} 折叠后括号不平衡，跳过该文件")
                continue
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
            changed.append(f"{path}({n}处" + (f"/{dropped}import" if dropped else "") + ")")
            total += n
    if not changed:
        print("PRUNE_SAME 9i: 无引擎等值比较可折叠")
        return 0
    print(f"PRUNE_9I: {len(changed)} 个文件 / {total} 处折叠")
    for c in changed:
        print("  - " + c)
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m",
                    "prune(batch9i): 引擎等值比较折叠为布尔常量"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
