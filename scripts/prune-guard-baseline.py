#!/usr/bin/env python3
"""拾阅：清理 build.gradle.kts 架构护栏基线里指向已删除文件的条目。

verifyConfigArchitecture 会校验「基线里的文件必须存在」，删除任何 UI 文件后
都要同步摘掉对应额度条目，否则构建早期就失败（本次就是 RssArticlesCompose）。
这里做成通用脚本：凡是基线键指向的文件已不存在，就删掉那一行。幂等，
对所有批次都适用，后续批次不用再单独处理。
"""
import pathlib
import re

ROOT = pathlib.Path(".")
SRC = ROOT / "app/src/main/java"
GRADLE = ROOT / "build.gradle.kts"

if not GRADLE.is_file():
    print("PRUNE_SKIP guard-baseline: build.gradle.kts 不存在")
    raise SystemExit(0)

missing = []
src = GRADLE.read_text(encoding="utf-8")
kept = []
for line in src.splitlines(True):
    m = re.match(r'\s*"(io/legado/app/[^"]+\.kt)"\s+to\s+\d+,?\s*$', line)
    if m and not (SRC / m.group(1)).is_file():
        print(f"PRUNE_BASELINE guard: 移除已删文件基线 {m.group(1)}")
        missing.append(m.group(1))
        continue
    kept.append(line)

if not missing:
    print("PRUNE_SAME guard-baseline: 无需清理")
    raise SystemExit(0)

GRADLE.write_text("".join(kept), encoding="utf-8")
print(f"PRUNE_DONE guard-baseline: 清理 {len(missing)} 条")
