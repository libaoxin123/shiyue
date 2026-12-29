#!/usr/bin/env python3
"""批次 12 二次修复：上一轮删掉 mochiGrouped / 引擎 import 后仍被引用的两处，
导致 Kotlin 编译报 Unresolved reference：SettingItem 的 mochiListDivider、TinySettingItems 的 mochiPressDeform。"""
import subprocess
import sys

C = "app/src/main/java/io/legado/app/ui/widget/components"

# 1) SettingItem：去掉 .then(if (mochiGrouped) mochiListDivider else Modifier)
p = C + "/settingItem/SettingItem.kt"
src = open(p, encoding="utf-8").read()
old = """        modifier = modifier
            .fillMaxWidth()
            .then(
                if (mochiGrouped) Modifier.mochiListDivider(if (painter != null || imageVector != null) 56.dp else 16.dp)
                else Modifier
            ),
"""
new = """        modifier = modifier
            .fillMaxWidth(),
"""
if old in src:
    src = src.replace(old, new, 1)
    open(p, "w", encoding="utf-8").write(src)
    print("PRUNE_12_R2: SettingItem 去掉 mochiListDivider 分支")
else:
    print("PRUNE_12_R2: SettingItem 未找到 mochiListDivider 分支")

# 2) TinySettingItems：pressModifier 恒为 Modifier
p = C + "/settingItem/TinySettingItems.kt"
src = open(p, encoding="utf-8").read()
old = """    val pressModifier = if (
        false && (rowClick != null || rowLongClick != null)
    ) {
        Modifier.mochiPressDeform(scale = 0.98f, follow = 0.dp)
    } else {
        Modifier
    }
"""
new = "    val pressModifier = Modifier\n"
if old in src:
    src = src.replace(old, new, 1)
    open(p, "w", encoding="utf-8").write(src)
    print("PRUNE_12_R2: TinySettingItems 去掉 mochiPressDeform 分支")
else:
    print("PRUNE_12_R2: TinySettingItems 未找到 mochiPressDeform 分支")

subprocess.run(["git", "add", "-A"])
subprocess.run(["git", "commit", "-m", "prune(batch12-repair2): 修掉两处残留引擎引用"])
subprocess.run(["git", "pull", "--rebase"])
subprocess.run(["git", "push"])
sys.exit(0)
