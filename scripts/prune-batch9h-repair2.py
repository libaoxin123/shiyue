#!/usr/bin/env python3
"""批次 9h 修复二：清理 when 合并后暴露的重复局部声明。

9h 把 when 分支体提平后，少数函数里出现同名 `val` 两次声明（原来分处两个分支，
合并后落在同一作用域）。本脚本按「同一缩进层级内同名 val 重复」检测，保留后一处
（通常是真正参与后续渲染的那份），删掉前面重复的声明。

幂等：没有重复声明时直接跳过。
"""
import os
import re
import subprocess
import sys

ROOT = "app/src/main/java"
KV = re.compile(r"^(\s*)val (\w+)(?::\s*[^=]+)?\s*=")


def find_duplicates(lines):
    seen = {}
    dups = []
    for i, ln in enumerate(lines):
        m = KV.match(ln)
        if not m:
            continue
        indent, name = m.group(1), m.group(2)
        key = (len(indent), name)
        if key in seen:
            between = lines[seen[key] + 1:i]
            if not any(b.strip() and len(b) - len(b.lstrip()) < len(indent) for b in between):
                dups.append((seen[key], i, name))
        seen[key] = i
    return dups


def main() -> int:
    changed = []
    for root, _dirs, files in os.walk(ROOT):
        for fn in sorted(files):
            if not fn.endswith(".kt"):
                continue
            path = os.path.join(root, fn)
            with open(path, encoding="utf-8") as f:
                lines = f.read().split("\n")
            dups = find_duplicates(lines)
            if not dups:
                continue
            drop = set()
            for first, second, name in dups:
                drop.add(first)
                print(f"PRUNE_REPAIR2: {path} 删除重复声明 {name}（第 {first + 1} 行，保留第 {second + 1} 行）")
            with open(path, "w", encoding="utf-8") as f:
                f.write("\n".join(ln for i, ln in enumerate(lines) if i not in drop))
            changed.append(path)
    if not changed:
        print("PRUNE_SAME repair2: 无重复局部声明")
        return 0
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m",
                    "fix(batch9h): 清理 when 合并后的重复局部声明"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
