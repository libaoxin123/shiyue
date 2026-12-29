#!/usr/bin/env python3
"""批次 9l4f：MainScreen 摘掉宽屏 Miuix 导航导轨与 useCouiIcons。

`useRail` 分支里原本是 `if (false) { MiuixNavigationRail(...) } else WideNavigationRail(...)`：
宽屏早就是 M3 的 `WideNavigationRail`，死掉的那一支只需要整段删掉，把 `} else ` 收成
直接调用。另删 `NavigationIcon` 的 `useCouiIcons`（恒 false，只为 COUI 的 24dp 图标留口）。
"""
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
TARGET = APP + "/ui/main/MainScreen.kt"

DEAD_START = (
    "            if (false) {\n"
    "                val miuixNavState = rememberNavigationRailState(\n"
)
DEAD_END = "            } else WideNavigationRail(\n"

DROP_IMPORTS = (
    "import top.yukonga.miuix.kmp.glass.GlassNavigationBar\n",
    "import top.yukonga.miuix.kmp.glass.GlassNavigationBarDefaults\n",
    "import top.yukonga.miuix.kmp.glass.GlassNavigationItem\n",
    "import top.yukonga.miuix.kmp.basic.FloatingActionButton\n",
    "import top.yukonga.miuix.kmp.basic.NavigationRailDefaults\n",
    "import top.yukonga.miuix.kmp.basic.NavigationRailValue\n",
    "import top.yukonga.miuix.kmp.basic.rememberNavigationRailState\n",
    "import top.yukonga.miuix.kmp.basic.NavigationRail as MiuixNavigationRail\n",
    "import top.yukonga.miuix.kmp.basic.NavigationRailItem as MiuixNavigationRailItem\n",
)

PAIRS = [
    (
        "    tint: Color = Color.Unspecified,\n    useCouiIcons: Boolean = false,\n) {",
        "    tint: Color = Color.Unspecified,\n) {",
    ),
    ("                                        useCouiIcons = false,\n", ""),
    (
        "            modifier = modifier.size(if (useCouiIcons) 24.dp else 40.dp)",
        "            modifier = modifier.size(40.dp)",
    ),
    (
        "            modifier = if (useCouiIcons) modifier.size(24.dp) else modifier,",
        "            modifier = modifier,",
    ),
    (
        "                    // 同 Miuix rail：标签文本已由 label 槽渲染，重复描述会被朗读两遍。",
        "                    // 标签文本已由 label 槽渲染，重复描述会被朗读两遍。",
    ),
    ("（Miuix 底栏 / 宽导轨）", "（窄底栏 / 宽导轨）"),
]


def main() -> int:
    before = open(TARGET, encoding="utf-8").read()
    if "rememberNavigationRailState" not in before and "useCouiIcons" not in before:
        print("PRUNE_SAME 9l4f: MainScreen 已无宽屏 Miuix 导航")
        return 0
    warn = []
    text = before
    if DEAD_START in text:
        i = text.find(DEAD_START)
        j = text.find(DEAD_END, i)
        if j < 0:
            warn.append("死分支末尾未找到，跳过导轨替换")
        else:
            text = text[:i] + "            WideNavigationRail(\n" + text[j + len(DEAD_END):]
    else:
        warn.append(f"死分支起点命中 {text.count(DEAD_START)} 处")
    for old, new in PAIRS:
        if old in text:
            text = text.replace(old, new, 1)
        else:
            warn.append(f"替换缺失：{old.strip().splitlines()[0][:42]}")
    for line in DROP_IMPORTS:
        if line in text:
            text = text.replace(line, "", 1)
    for w in warn:
        print(f"PRUNE_WARN 9l4f: {w}")
    for k in ("MiuixNavigationRail", "rememberNavigationRailState", "GlassNavigationBar",
              "useCouiIcons", "top.yukonga.miuix"):
        if k in text:
            print(f"PRUNE_WARN 9l4f: 仍有残留 {k}，跳过")
            return 1
    if text.count("{") - text.count("}") != before.count("{") - before.count("}"):
        print("PRUNE_WARN 9l4f: 大括号增量不一致，跳过")
        return 1
    open(TARGET, "w", encoding="utf-8").write(text)
    print(f"PRUNE_9L4F: MainScreen {len(before.splitlines())} -> {len(text.splitlines())} 行")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l4f): MainScreen 宽屏只留 M3 导轨"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
