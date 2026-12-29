#!/usr/bin/env python3
"""批次 16：底部导航 M3 Expressive 动效打磨（美化第一批）。

1) 选中图标弹性放大（1.10），未选中轻微收小（0.92），弹簧动画 damping 0.55 / MediumLow，
   电纸书主题下不缩放，保持静态。
2) 标签字重：选中 SemiBold、未选中 Medium，字距 0.2sp，行内层次更清楚。
只动 AppNavigationBar.kt，导航条尺寸与配色都不变。
幂等：ExpressiveNavIcon 已存在 / 标签已带字重则跳过。
"""
from prune13_common import *

NAV = "app/src/main/java/io/legado/app/ui/widget/components/navigation/AppNavigationBar.kt"

OLD_ICON = """                icon = {
                    EInkSelectedIndicatorBox(
                        selected = isEInkTheme && selected,
                        outlineColor = eInkOutlineColor,
                        content = m3Icon,
                    )
                },
"""

NEW_ICON = """                icon = {
                    ExpressiveNavIcon(
                        selected = selected,
                        animate = !isEInkTheme,
                    ) {
                        EInkSelectedIndicatorBox(
                            selected = isEInkTheme && selected,
                            outlineColor = eInkOutlineColor,
                            content = m3Icon,
                        )
                    }
                },
"""

OLD_LABEL = """                    {
                        AnimatedText(labelString)
                    }
"""

NEW_LABEL = """                    {
                        AnimatedText(
                            text = labelString,
                            fontWeight = if (selected) FontWeight.SemiBold else FontWeight.Medium,
                            letterSpacing = 0.2.sp,
                        )
                    }
"""

IMPORTS = (
    "import androidx.compose.animation.core.Spring\n",
    "import androidx.compose.animation.core.animateFloatAsState\n",
    "import androidx.compose.animation.core.spring\n",
)

HELPER = """@Composable
private fun ExpressiveNavIcon(
    selected: Boolean,
    animate: Boolean,
    content: @Composable () -> Unit,
) {
    val scale = animateFloatAsState(
        targetValue = when {
            !animate -> 1f
            selected -> 1.10f
            else -> 0.92f
        },
        animationSpec = spring(
            dampingRatio = 0.55f,
            stiffness = Spring.StiffnessMediumLow,
        ),
        label = "nav-icon-scale",
    )
    Box(
        modifier = Modifier.graphicsLayer {
            scaleX = scale.value
            scaleY = scale.value
        },
        contentAlignment = Alignment.Center,
    ) {
        content()
    }
}

"""


def run():
    warn = []
    p = NAV
    src = read(p)

    if "ExpressiveNavIcon" in src:
        print("PRUNE_16: 图标动效已存在，跳过")
    else:
        if OLD_ICON not in src:
            warn.append("找不到 icon 锚点")
        else:
            src = src.replace(OLD_ICON, NEW_ICON, 1)
        if OLD_LABEL not in src:
            warn.append("找不到 label 锚点")
        else:
            src = src.replace(OLD_LABEL, NEW_LABEL, 1)
        anchor = "@Composable\nprivate fun EInkSelectedIndicatorBox("
        if anchor not in src:
            warn.append("找不到 EInkSelectedIndicatorBox 锚点")
        else:
            src = src.replace(anchor, HELPER + anchor, 1)
        imp_anchor = "import androidx.compose.material3.BottomAppBarDefaults\n"
        if imp_anchor in src:
            add = "".join(i for i in IMPORTS if i not in src)
            src = src.replace(imp_anchor, add + imp_anchor, 1)
        add_gfx = "import androidx.compose.ui.graphics.graphicsLayer\n"
        imp2 = "import androidx.compose.ui.graphics.drawscope.Stroke\n"
        if add_gfx not in src:
            src = src.replace(imp2, add_gfx + imp2, 1)
        write(p, src)
        print("PRUNE_16: 底部导航加入弹性缩放与标签字重")

    for w in warn:
        print("PRUNE_WARN 16: " + w)

    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch16): 底部导航 M3 Expressive 动效与标签字重"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(run())
