#!/usr/bin/env python3
# 批次 17：应用图标「朱印拾字」落地校验（只读，不改文件，幂等）
import pathlib
import sys

ROOT = pathlib.Path(".")
FG = ROOT / "app/src/main/res/drawable/ic_launcher_foreground.xml"
FM = ROOT / "app/src/main/res/drawable/ic_launcher_foreground_m.xml"
BG = ROOT / "app/src/main/res/values/shiyue_colors.xml"
ANY = [ROOT / "app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml",
       ROOT / "app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml"]

errors = []

for p in [FG, FM, BG] + ANY:
    if not p.exists():
        errors.append(f"缺失：{p}")

if FG.exists():
    t = FG.read_text(encoding="utf-8")
    if "#B4553C" not in t or "#241F1B" not in t:
        errors.append("前景矢量不是朱印拾字配色（期望 #B4553C / #241F1B）")
if FM.exists() and "#FFFFFF" not in FM.read_text(encoding="utf-8"):
    errors.append("单色版不是 #FFFFFF")
if BG.exists() and "shiyue_launcher_bg" not in BG.read_text(encoding="utf-8"):
    errors.append("缺少 shiyue_launcher_bg 颜色")
for p in ANY:
    if p.exists():
        t = p.read_text(encoding="utf-8")
        if "@color/shiyue_launcher_bg" not in t:
            errors.append(f"{p.name} 底色未指向 shiyue_launcher_bg")
        if "ic_launcher_foreground_m" not in t:
            errors.append(f"{p.name} 缺 monochrome")

if errors:
    print("PRUNE_FAIL 批次 17 图标校验：")
    for e in errors:
        print("  - " + e)
    sys.exit(1)

print("PRUNE_OK 批次 17：图标资源齐备（前景 / 单色 / 宣纸底色 / adaptive-icon）")
