#!/usr/bin/env python3
"""批次 6 修补：清掉漫画页面操作面板切除后残留的右括号行。

批次 6 在部分分支上把 `MangaReaderPageActionsSheet(...)` 的多行实参删掉了，
但末尾的 `} })` 行没被带走，导致 `?.let { }` 块多一层闭合。
本脚本幂等：只在「单行调用后的下一行是 `} })`」时删除该行。
"""
import pathlib
import subprocess

P = pathlib.Path("app/src/main/java/io/legado/app/ui/book/manga/MangaReaderScreen.kt")
CALL = "MangaReaderPageActionsSheet(sheet.companionPageKey != null, onIntent)"

if not P.is_file():
    print(f"PRUNE_WARN repair-sh: {P} 不存在")
    raise SystemExit(0)

lines = P.read_text(encoding="utf-8").splitlines(True)
out, i, removed = [], 0, 0
while i < len(lines):
    out.append(lines[i])
    if lines[i].strip() == CALL and i + 1 < len(lines) and lines[i + 1].strip() == "} })":
        print("PRUNE_BLOCK repair-sh: 删除残留的 `} })` 行")
        removed += 1
        i += 2
        continue
    i += 1

if not removed:
    print("PRUNE_SAME repair-sh: 无残留")
    raise SystemExit(0)

P.write_text("".join(out), encoding="utf-8")
subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    ["git", "config", "user.email",
     "41898282+github-actions[bot]@users.noreply.github.com"],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(["git", "commit", "-m", "fix(batch6): 清掉页面操作面板残留括号"], check=True)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 残留已清理")
