#!/usr/bin/env python3
"""批次 17：应用图标「朱印拾字」（方案 D）自愈式落地。

不依赖 MCP 写入是否被保留：每次构建都保证这 5 个资源文件的内容正确；
文件已在且内容一致时什么都不做（幂等，不产生空提交）。
"""
import pathlib
import subprocess
import sys

FG = """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#00000000"
        android:pathData="M35,29 L73,29 A6,6 0 0 1 79,35 L79,73 A6,6 0 0 1 73,79 L35,79 A6,6 0 0 1 29,73 L29,35 A6,6 0 0 1 35,29 Z"
        android:strokeWidth="1.8"
        android:strokeColor="#B4553C" />
    <path
        android:fillColor="#241F1B"
        android:pathData="M52.09,48.54 L52.33,49.44 L62.24,49.44 C62.67,49.44 62.98,49.28 63.08,48.94 C61.93,47.70 59.86,45.88 59.86,45.88 L58.03,48.54 Z M58.62,38.69 C59.64,43.80 62.12,47.73 65.24,50.49 C65.52,49.10 66.45,47.70 67.97,47.27 L68.00,46.87 C64.53,45.13 60.79,42.50 59.08,38.32 C59.92,38.26 60.23,38.07 60.32,37.67 L55.31,36.53 C54.56,41.02 50.97,47.70 47.41,51.33 L47.66,51.63 C52.27,48.85 56.64,43.99 58.62,38.69 Z M50.17,53.37 L50.17,65.54 L50.69,65.54 C52.12,65.54 53.63,64.76 53.63,64.42 L53.63,62.75 L61.10,62.75 L61.10,65.23 L61.68,65.23 C62.86,65.23 64.69,64.58 64.72,64.36 L64.72,54.92 C65.40,54.76 65.83,54.45 66.05,54.20 L62.46,51.45 L60.79,53.37 L53.82,53.37 L50.17,51.91 Z M53.63,61.88 L53.63,54.24 L61.10,54.24 L61.10,61.88 Z M38.00,51.23 L39.70,55.35 C40.04,55.20 40.35,54.82 40.45,54.42 L42.43,53.06 L42.43,61.17 C42.43,61.54 42.30,61.67 41.84,61.67 C41.28,61.67 38.74,61.51 38.74,61.51 L38.74,61.94 C40.04,62.19 40.63,62.53 41.00,63.06 C41.41,63.62 41.53,64.45 41.59,65.54 C45.37,65.20 45.86,63.86 45.86,61.42 L45.86,50.58 C47.44,49.37 48.71,48.35 49.70,47.55 L49.55,47.24 L45.86,48.60 L45.86,44.64 L50.26,44.64 C50.69,44.64 51.00,44.48 51.10,44.14 C50.04,43.03 48.22,41.36 48.22,41.36 L46.58,43.77 L45.86,43.77 L45.86,37.80 C46.64,37.67 46.95,37.36 47.01,36.90 L42.43,36.46 L42.43,43.77 L38.40,43.77 L38.65,44.64 L42.43,44.64 L42.43,49.81 C40.51,50.46 38.90,50.98 38.00,51.23 Z" />
    <path
        android:fillColor="#B4553C"
        android:pathData="M71,69 L76,69 A2,2 0 0 1 78,71 L78,76 A2,2 0 0 1 76,78 L71,78 A2,2 0 0 1 69,76 L69,71 A2,2 0 0 1 71,69 Z" />
</vector>
"""

FM = FG.replace('android:strokeColor="#B4553C"', 'android:strokeColor="#FFFFFF"').replace(
    'android:fillColor="#241F1B"', 'android:fillColor="#FFFFFF"'
).replace('android:fillColor="#B4553C"', 'android:fillColor="#FFFFFF"')

COLORS = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <!-- 应用图标底色：宣纸米白（方案 D · 朱印拾字） -->
    <color name="shiyue_launcher_bg">#F8F3E7</color>
</resources>
"""

ADAPTIVE = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/shiyue_launcher_bg" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
    <monochrome android:drawable="@drawable/ic_launcher_foreground_m" />
</adaptive-icon>
"""

FILES = {
    "app/src/main/res/drawable/ic_launcher_foreground.xml": FG,
    "app/src/main/res/drawable/ic_launcher_foreground_m.xml": FM,
    "app/src/main/res/values/shiyue_colors.xml": COLORS,
    "app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml": ADAPTIVE,
    "app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml": ADAPTIVE,
}


def run():
    changed = []
    for rel, text in FILES.items():
        p = pathlib.Path(rel)
        cur = p.read_text(encoding="utf-8") if p.is_file() else None
        if cur != text:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            changed.append(rel)

    if not changed:
        print("PRUNE_SAME 17: 图标资源已是朱印拾字，无需改动")
        return 0

    print("PRUNE_17: 写回图标资源 " + ", ".join(changed))
    subprocess.run(["git", "add", "-A"], check=True)
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
    subprocess.run(
        ["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"],
        check=True,
    )
    subprocess.run(["git", "commit", "-m", "feat(icon): 朱印拾字（批次 17 自愈写回）"], check=True)
    subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
    subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
    return 0


if __name__ == "__main__":
    sys.exit(run())
