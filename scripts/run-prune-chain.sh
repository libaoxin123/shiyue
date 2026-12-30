#!/usr/bin/env bash
# 拾阅裁剪链：按固定顺序执行全部 prune 脚本，日志写入 /tmp/prune.log。
# 后续批次只需在 CHAIN 里追加脚本名（本文件改动也会触发构建），workflow 不用再改。
# 容错：某脚本因「改动已全部落地、无东西可提交」而退出非 0 时，视为跳过而非失败。
# rev: prune-chain-51（批次 23：关于页「开发人员」等项目链接指向本仓库）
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
  prune-batch9g.py
  prune-batch9h-repair.py
  prune-batch9h-repair2.py
  prune-batch9i.py
  prune-batch9k.py
  prune-batch9l1.py
  prune-batch9l1-repair.py
  prune-batch9l2.py
  prune-batch9l3.py
  prune-batch9l4.py
  prune-batch9l4c.py
  prune-batch9l4d.py
  prune-batch9l4e.py
  prune-batch9l4f.py
  prune-batch9l5a.py
  prune-batch9l5b.py
  prune-batch9l5c.py
  prune-batch9l5d.py
  prune-batch9l5e.py
  prune-batch9l6a.py
  prune-batch9l6b.py
  prune-batch9l6b-repair.py
  prune-batch9l6c.py
  prune-batch9l6d.py
  prune-batch11.py
  prune-batch12.py
  prune-batch12-repair.py
  prune-batch12-repair2.py
  prune-batch13a.py
  prune-batch13b.py
  prune-batch13c.py
  prune-batch13-repair.py
  prune-batch14.py
  prune-batch14-repair.py
  prune-batch15.py
  prune-batch16.py
  prune-batch17-icon.py
  prune-batch18-locale.py
  prune-batch19-perf.py
  prune-batch20-stats-import.py
  prune-batch21-reader-perf.py
  prune-batch22-version.py
  prune-batch23-about-links.py
  prune-empty-koin.py
  prune-guard-baseline.py
)

for s in "${CHAIN[@]}"; do
  echo "=== $s ===" | tee -a "$LOG"
  if python3 "scripts/$s" 2>&1 | tee -a "$LOG"; then
    continue
  fi
  if git diff --quiet && git diff --cached --quiet; then
    echo "PRUNE_INFO $s: 无新改动（幂等重跑），继续" | tee -a "$LOG"
  else
    echo "PRUNE_FAIL $s: 执行失败且工作树有未提交改动" | tee -a "$LOG"
    exit 1
  fi
done
