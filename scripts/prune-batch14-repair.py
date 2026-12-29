#!/usr/bin/env python3
"""批次 14 修补：摘掉三套引擎后残留的两处 Kotlin 死声明。

- IconSwitch.kt: 删掉未被任何地方调用的 OxygenEInkSwitch（唯一还在用 io.oxygenx 的地方）
- MiuixScrollBehavior.kt: 删掉未被任何地方使用的 OxygenGlassScrollBehavior 类（M3 / Miuix 两个实现保留）
幂等：锚点不存在直接跳过。
"""
import os

from prune13_common import *


def drop_decl(path, anchor):
    if not os.path.exists(path):
        return False
    src = read(path)
    idx = src.find(anchor)
    if idx < 0:
        return False
    start = src.rfind("\n\n", 0, idx)
    start = 0 if start < 0 else start + 1
    brace = src.find("{", idx)
    depth = 0
    i = brace
    while i < len(src):
        c = src[i]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                break
        i += 1
    end = src.find("\n", i) + 1
    return start, end, src


def run():
    warn = []

    p = "app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt"
    hit = drop_decl(p, "private fun OxygenEInkSwitch(")
    if hit:
        start, end, src = hit
        body = src[start:end]
        cut = src[:start] + src[end:]
        if "@Composable" not in body:
            warn.append(p + " 删除块未含 @Composable")
        for imp in (
            "import androidx.compose.ui.graphics.Color\n",
            "import io.legado.app.ui.theme.LegadoTheme\n",
            "import io.legado.app.ui.theme.LocalAppUiConfiguration\n",
        ):
            if imp in cut and imp.split(".")[-1].split("\n")[0] not in cut.replace(imp, ""):
                cut = cut.replace(imp, "", 1)
        write(p, cut)
        print("PRUNE_14R: 删除 OxygenEInkSwitch")

    p = "app/src/main/java/io/legado/app/ui/widget/components/topbar/MiuixScrollBehavior.kt"
    hit = drop_decl(p, "class OxygenGlassScrollBehavior(")
    if hit:
        start, end, src = hit
        write(p, src[:start] + src[end:])
        print("PRUNE_14R: 删除 OxygenGlassScrollBehavior")

    left = []
    for root, dirs, files in os.walk("app/src/main"):
        dirs[:] = [d for d in dirs if d not in ("res", "assets", "build")]
        for name in files:
            if not name.endswith(".kt"):
                continue
            fp = os.path.join(root, name)
            body = read(fp)
            for key in ("io.oxygenx", "io.github.feice11", "io.github.itoseo"):
                if key in body:
                    left.append(fp + " (" + key + ")")
                    break
    print("PRUNE_14R: kotlin 残留 " + ("无" if not left else ", ".join(left)))
    for w in warn:
        print("PRUNE_WARN 14R: " + w)

    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch14-repair): 删掉 OxygenEInkSwitch / OxygenGlassScrollBehavior 死声明"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(run())
