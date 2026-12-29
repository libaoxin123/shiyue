#!/usr/bin/env python3
"""批次 12 修复：SettingCard 的假分组块在 prune-batch12.py 里正则没命中，
留下了半截 `if (false && LocalMochiSettingsGroup.current |` 残句，这里补掉。"""
import subprocess
import sys

P = "app/src/main/java/io/legado/app/ui/widget/components/card/SettingCard.kt"

src = open(P, encoding="utf-8").read()
bad = "    if (false && LocalMochiSettingsGroup.current |    val baseColors"
if bad in src:
    src = src.replace(bad, "    val baseColors", 1)
    print("PRUNE_12_REPAIR: SettingCard 残句已修复")
else:
    print("PRUNE_12_REPAIR: 无残句，跳过")
for line in (
    "import io.legado.app.ui.widget.components.LocalMochiSettingsGroup\n",
    "import io.legado.app.ui.widget.components.LocalCouiSettingsGroup\n",
):
    src = src.replace(line, "", 1)
open(P, "w", encoding="utf-8").write(src)

subprocess.run(["git", "add", "-A"])
subprocess.run(["git", "commit", "-m", "prune(batch12-repair): 修复 SettingCard 假分组残句"])
subprocess.run(["git", "pull", "--rebase"])
subprocess.run(["git", "push"])
sys.exit(0)
