#!/usr/bin/env python3
"""拾阅裁剪批次 5b：清掉两个 AI 设置 ViewModel 的多行 Koin 注册。

批次 5 只处理了单行 viewModelOf(::Xxx)，漏了
viewModel { (providerId: String?) -> AiProviderEditViewModel(...) } 这种多行块。
这里按「向上找 viewModel {、向下找同缩进 }」整块删除，幂等。
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
KOIN = "app/src/main/java/io/legado/app/di/appModule.kt"
NAMES = ("AiProviderEditViewModel", "AiModelEditViewModel")

path = ROOT / KOIN
src = path.read_text(encoding="utf-8")
lines = src.splitlines(True)
drop = set()
removed = 0

for name in NAMES:
    for idx, line in enumerate(lines):
        if idx in drop:
            continue
        if f"{name}(" in line and not line.strip().startswith("import "):
            open_idx = None
            for back in range(idx, max(idx - 6, -1), -1):
                if lines[back].strip().startswith("viewModel {"):
                    open_idx = back
                    break
            if open_idx is None:
                print(f"PRUNE_WARN koin-{name}: 找不到 viewModel 块首")
                continue
            indent = len(lines[open_idx]) - len(lines[open_idx].lstrip(" "))
            close_idx = None
            for fwd in range(open_idx + 1, min(open_idx + 15, len(lines))):
                if lines[fwd].rstrip("\n") == " " * indent + "}":
                    close_idx = fwd
                    break
            if close_idx is None:
                print(f"PRUNE_WARN koin-{name}: 找不到块尾")
                continue
            print(f"PRUNE_BLOCK koin: {name} 整块 {close_idx - open_idx + 1} 行")
            for i in range(open_idx, close_idx + 1):
                drop.add(i)
            removed += 1
            break

if not removed:
    print("PRUNE_NOOP Koin 注册块已清理")
    raise SystemExit(0)

path.write_text("".join(l for i, l in enumerate(lines) if i not in drop), encoding="utf-8")
print(f"PRUNE_SUMMARY 删除 {removed} 个 Koin 注册块")

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    ["git", "config", "user.email",
     "41898282+github-actions[bot]@users.noreply.github.com"],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(
    ["git", "commit", "-m", "prune(batch5b): 清理 AI 设置 ViewModel 的多行 Koin 注册"],
    check=True,
)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 5b 已提交")
