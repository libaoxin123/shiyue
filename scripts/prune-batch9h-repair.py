#!/usr/bin/env python3
"""批次 9h 修复：回滚误删 import 的 9h，再用保守清理重做。"""
import importlib.util
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("g9", os.path.join(HERE, "prune-batch9g.py"))
g9 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g9)

BATCH9H = importlib.util.spec_from_file_location("h9", os.path.join(HERE, "prune-batch9h.py"))
h9 = importlib.util.module_from_spec(BATCH9H)
BATCH9H.loader.exec_module(h9)

ENGINE_IMPORT = re.compile(r"ComposeEngine|miuix|mochi|coui|oxygenx|itos|feice|yukonga", re.I)
KEEP_NAMES = {"getValue", "setValue", "provideDelegate"}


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


def revert_9h() -> int:
    sha = subprocess.run(
        ["git", "log", "--format=%H", "--grep=prune(batch9h)", "-1"],
        capture_output=True, text=True, check=True).stdout.strip()
    if not sha:
        print("PRUNE_INFO repair: 无 9h 提交可回滚")
        return 0
    already = subprocess.run(
        ["git", "log", "--format=%H", "--grep=revert(batch9h)", "-1"],
        capture_output=True, text=True, check=True).stdout.strip()
    if already:
        print("PRUNE_INFO repair: 9h 已回滚过")
        return 0
    r = subprocess.run(["git", "revert", "--no-edit", sha])
    if r.returncode != 0:
        print("PRUNE_WARN repair: 回滚冲突，跳过")
        subprocess.run(["git", "revert", "--abort"])
        return 1
    print(f"PRUNE_REPAIR: 已回滚 9h（{sha[:8]}）")
    return 1


def main() -> int:
    revert_9h()
    log = []
    changed = []
    for rel in h9.FILES:
        path = os.path.join(g9.BASE, rel)
        if not os.path.exists(path):
            log.append(f"PRUNE_WARN repair: 缺文件 {rel}")
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if "ComposeEngine" not in text:
            continue
        new, n = g9.prune_when(text, log)
        new = g9.unwrap_single_when(new, log)
        new, dropped = g9.drop_unused_engine_val(new)
        new, unused_imports = cleanup_imports(new)
        if unused_imports:
            log.append(f"PRUNE_REPAIR import: {rel} 清掉 {unused_imports} 条引擎 import")
        if n or dropped:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
            changed.append(f"{rel}({n}段" + (f"/{dropped}变量" if dropped else "") + ")")
    for line in log:
        print(line)
    if not changed:
        print("PRUNE_SAME repair: 9h 内容已收敛")
        return 0
    print(f"PRUNE_REPAIR: 重新应用 {len(changed)} 个文件")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m",
                    "prune(batch9h): 重做全仓 when 收敛（保留 Compose 委托 import）"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
