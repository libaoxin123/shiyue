#!/usr/bin/env python3
"""拾阅：清理 Koin 模块里被删 ViewModel 留下的空注册块。

早期删除脚本按单行删注册时会把 `viewModel { ... ->` 和 `}` 留下，
形成空 lambda，Kotlin 报 `Cannot infer type for type parameter 'T'`。
本脚本把「`viewModel {` 行紧跟只有 `}` 的行」这种空块整块删掉。幂等。
"""
import pathlib
import re

KOIN = pathlib.Path("app/src/main/java/io/legado/app/di/appModule.kt")

if not KOIN.is_file():
    print("PRUNE_SKIP empty-koin: appModule.kt 不存在")
    raise SystemExit(0)

lines = KOIN.read_text(encoding="utf-8").splitlines(True)
opener = re.compile(r"^\s*viewModel \{.*$")
closer = re.compile(r"^\s*\}\s*$")

drop = set()
hits = 0
i = 0
while i < len(lines) - 1:
    if opener.match(lines[i]) and closer.match(lines[i + 1]):
        print(f"PRUNE_EMPTY koin: {lines[i].strip()}")
        drop.add(i)
        drop.add(i + 1)
        hits += 1
        i += 2
        continue
    i += 1

if not hits:
    print("PRUNE_SAME empty-koin: 没有空注册块")
    raise SystemExit(0)

KOIN.write_text("".join(l for idx, l in enumerate(lines) if idx not in drop), encoding="utf-8")
print(f"PRUNE_DONE empty-koin: 清理 {hits} 个空块")
