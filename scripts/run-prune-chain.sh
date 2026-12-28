#!/usr/bin/env bash
# 拾阅裁剪链：按固定顺序执行全部 prune 脚本，日志写入 /tmp/prune.log。
# 后续批次只需在 CHAIN 里追加脚本名（本文件改动也会触发构建），workflow 不用再改。
set -euo pipefail

LOG=/tmp/prune.log
: > "$LOG"

CHAIN=(
  prune-batch1.py
  prune-batch2.py
  prune-batch3.py
  prune-batch4.py
  prune-batch5.py
  prune-batch5b.py
  prune-batch6.py
  prune-batch6-repair.py
  prune-batch7.py
  prune-batch8a.py
  prune-batch9a.py
  prune-batch9b.py
  prune-batch9c.py
  prune-batch9d.py
  prune-batch9e.py
  prune-empty-koin.py
  prune-guard-baseline.py
)

for s in "${CHAIN[@]}"; do
  echo "=== $s ===" | tee -a "$LOG"
  python3 "scripts/$s" 2>&1 | tee -a "$LOG"
done
