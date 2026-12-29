#!/usr/bin/env python3
"""批次 15：资源瘦身——收语言，压 resources.arsc。

1) app/build.gradle.kts 的 android{} 里加 androidResources.localeFilters = ["zh"]，
   让 AndroidX / miuix 等依赖里几十种语言的翻译在打包时被剔除（AGP 9 已移除 defaultConfig.resourceConfigurations）。
2) 删掉 values-zh-rHK / values-zh-rTW 两套繁中资源（三张 XML 各 ~250KB），
   繁体设备回落到 values/values-zh-rCN，不影响功能。
幂等：配置已存在就跳过，目录不存在就跳过。
"""
import os

from prune13_common import *

LOCALE_BLOCK = (
    "    androidResources {\n"
    "        // 只打包中文资源，依赖库里的其它语言翻译在构建时被剔除\n"
    "        localeFilters += listOf(\"zh\")\n"
    "    }\n"
    "\n"
)

TRAD_DIRS = (
    "app/src/main/res/values-zh-rHK",
    "app/src/main/res/values-zh-rTW",
)


def do_gradle(warn):
    p = "app/build.gradle.kts"
    src = read(p)
    if "localeFilters" in src:
        print("PRUNE_15: localeFilters 已存在，跳过")
        return
    anchor = "    buildFeatures {\n"
    if anchor not in src:
        warn.append(p + " 找不到 buildFeatures 锚点")
        return
    src = src.replace(anchor, LOCALE_BLOCK + anchor, 1)
    write(p, src)
    print("PRUNE_15: 加入 localeFilters")


def run():
    warn = []
    do_gradle(warn)

    for d in TRAD_DIRS:
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            os.remove(os.path.join(d, name))
        os.rmdir(d)
        print("PRUNE_15: 删除 " + d)

    print("PRUNE_15: 保留语言 default + zh（简中）")
    for w in warn:
        print("PRUNE_WARN 15: " + w)

    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch15): localeFilters 收中文 + 删繁中资源"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(run())
