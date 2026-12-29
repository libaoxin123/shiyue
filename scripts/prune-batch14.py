#!/usr/bin/env python3
"""批次 14（9l7）：摘掉 coui / mochi / oxygenx 三套引擎，只留 miuix 视觉层。

- 删 build 配置里的三套依赖：settings.gradle 的 oxygenx / ui-forks 仓库、libs.versions.toml 的版本与条目、
  app/build.gradle.kts 的 implementation 与 mochi-compat 插件
- 删 gradle/oxygenx-repository.gradle、app/mochi-compat.gradle、vendor/oxygenx（4.7MB 预打包 Maven）
- .gitmodules 去掉 coui / mochi 子模块，prepare-ui-forks.py 的 FORKS 清空（只留 miuix 校验）
- AndroidManifest 的 overrideLibrary 去掉 com.itos.coui 三条
幂等：锚点找不到就跳过，文件不存在就跳过。
"""
import os
import shutil

from prune13_common import *


def drop_line(src, line, rel, warn):
    if line not in src:
        warn.append(rel + " 未找到：" + line.strip())
        return src
    return src.replace(line, "", 1)


def do_gradle(warn):
    # ---------- settings.gradle
    p = "settings.gradle"
    src = read(p)
    src = drop_line(src, "apply from: 'gradle/oxygenx-repository.gradle'\n", p, warn)
    src = drop_line(
        src,
        "        exclusiveContent {\n"
        "            forRepository {\n"
        "                maven {\n"
        "                    name = 'pinnedOxygenx'\n"
        "                    url = uri(settings.ext.oxygenxMavenRepository)\n"
        "                }\n"
        "            }\n"
        "            filter { includeGroup('io.oxygenx') }\n"
        "        }\n",
        p,
        warn,
    )
    src = drop_line(
        src,
        "        // 固定 fork 只读取本项目生成的 Maven 产物，避免命中开发机旧包或回落到上游。\n"
        "        // 首次构建运行 python scripts/prepare-ui-forks.py，CI 由公共 action 执行。\n"
        "        exclusiveContent {\n"
        "            forRepository {\n"
        "                maven {\n"
        "                    name = 'pinnedUiForks'\n"
        "                    url = uri(file('build/ui-forks/maven'))\n"
        "                }\n"
        "            }\n"
        "            filter {\n"
        "                includeModule('io.github.feice11', 'mochi-compose')\n"
        "                includeModule('io.github.feice11', 'mochi-ios')\n"
        "                includeModule('io.github.itoseo', 'coui')\n"
        "                includeModule('io.github.itoseo', 'coui-material3')\n"
        "                includeModule('io.github.itoseo', 'coui-icons')\n"
        "            }\n"
        "        }\n",
        p,
        warn,
    )
    write(p, src)

    # ---------- libs.versions.toml
    p = "gradle/libs.versions.toml"
    src = read(p)
    for line in (
        'oxygenx = "0.0.2-local.10"\n',
        'mochi = "0.4.0-legado.6e76e36ebac6"\n',
        'coui = "0.1.0-legado.25b4e6cc326a"\n',
        'oxygenx-bom = { module = "io.oxygenx:oxygenx-bom", version.ref = "oxygenx" }\n',
        'oxygenx-ui = { module = "io.oxygenx:oxygenx-ui" }\n',
        'oxygenx-icons-material = { module = "io.oxygenx:oxygenx-icons-material" }\n',
        'oxygenx-material3 = { module = "io.oxygenx:oxygenx-material3" }\n',
        'mochi-compose = { module = "io.github.feice11:mochi-compose", version.ref = "mochi" }\n',
        'mochi-ios = { module = "io.github.feice11:mochi-ios", version.ref = "mochi" }\n',
        'coui-material3 = { module = "io.github.itoseo:coui-material3", version.ref = "coui" }\n',
        'coui-icons = { module = "io.github.itoseo:coui-icons", version.ref = "coui" }\n',
    ):
        src = drop_line(src, line, p, warn)
    write(p, src)

    # ---------- app/build.gradle.kts
    p = "app/build.gradle.kts"
    src = read(p)
    for line in (
        'apply(from = "mochi-compat.gradle")\n',
        "    implementation(platform(libs.oxygenx.bom))\n",
        "    implementation(libs.oxygenx.ui)\n",
        "    implementation(libs.oxygenx.icons.material)\n",
        "    implementation(libs.oxygenx.material3)\n",
        "    implementation(libs.mochi.compose)\n",
        "    implementation(libs.mochi.ios)\n",
        "    implementation(libs.coui.material3)\n",
        "    implementation(libs.coui.icons)\n",
    ):
        src = drop_line(src, line, p, warn)
    write(p, src)

    # ---------- AndroidManifest
    p = "app/src/main/AndroidManifest.xml"
    src = read(p)
    src = drop_line(src, "    <!-- COUI entry points are isolated behind the Android 14 theme gate. -->\n", p, warn)
    src = src.replace(
        'tools:overrideLibrary="top.yukonga.miuix.kmp.blur,top.yukonga.miuix.kmp.glass,'
        'com.itos.coui,com.itos.coui.material3,com.itos.coui.icons"',
        'tools:overrideLibrary="top.yukonga.miuix.kmp.blur,top.yukonga.miuix.kmp.glass"',
    )
    write(p, src)

    # ---------- .gitmodules
    p = ".gitmodules"
    src = read(p)
    src = drop_line(
        src,
        '[submodule "modules/coui"]\n'
        "\tpath = modules/coui\n"
        "\turl = https://github.com/HapeLee/COUI-Kit.git\n",
        p,
        warn,
    )
    src = drop_line(
        src,
        '[submodule "modules/mochi"]\n'
        "\tpath = modules/mochi\n"
        "\turl = https://github.com/HapeLee/mochi-compose.git\n",
        p,
        warn,
    )
    write(p, src)

    # ---------- prepare-ui-forks.py
    p = "scripts/prepare-ui-forks.py"
    src = read(p)
    src = drop_line(
        src,
        "FORKS = (\n"
        '    ("coui", "io.github.itoseo", ("coui", "coui-material3", "coui-icons")),\n'
        '    ("mochi", "io.github.feice11", ("mochi-compose", "mochi-ios")),\n'
        ")\n",
        p,
        warn,
    )
    if "FORKS = ()" not in src:
        src = src.replace(
            "def validate_fork(",
            "FORKS = ()\n\n\ndef validate_fork(",
            1,
        )
    write(p, src)


DELETE_FILES = [
    "gradle/oxygenx-repository.gradle",
    "app/mochi-compat.gradle",
]
DELETE_DIRS = ["vendor/oxygenx", "modules/coui", "modules/mochi"]


def run():
    warn = []
    for f in DELETE_FILES:
        if os.path.exists(f):
            os.remove(f)
            print("PRUNE_14: 删除 " + f)
    for d in DELETE_DIRS:
        if os.path.isdir(d):
            shutil.rmtree(d)
            print("PRUNE_14: 删除目录 " + d)

    do_gradle(warn)

    for cmd in (
        ["git", "rm", "-r", "--cached", "--ignore-unmatch", "modules/coui"],
        ["git", "rm", "-r", "--cached", "--ignore-unmatch", "modules/mochi"],
    ):
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    left = []
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in (".git", "build", "modules", "vendor", ".gradle", "scripts")]
        for name in files:
            if not name.endswith((".gradle", ".kts", ".toml", ".py", ".xml")):
                continue
            p = os.path.join(root, name)
            if p.startswith("./app/src/main/res"):
                continue
            body = read(p)
            for key in ("oxygenx", "mochi-compose", "mochi-ios", "coui-material3", "coui-icons"):
                if key in body:
                    left.append(p + " (" + key + ")")
                    break
    print("PRUNE_14: 构建层残留 " + ("无" if not left else ", ".join(left)))
    for w in warn:
        print("PRUNE_WARN 14: " + w)

    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch14/9l7): 摘掉 coui/mochi/oxygenx 三套引擎依赖"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(run())
