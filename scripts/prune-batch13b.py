#!/usr/bin/env python3
"""批次 13b（9l6f）：MainNavigationTransition 与 AnimatedText 去 Mochi 化。

幂等：两个目标文件已迁移过时直接跳过（裁剪链重跑不会重复插入声明）。
"""
from prune13_common import *

# ---------------------------------------------------------------- 2) 导航动画
def do_navigation_transition(warn):
    p = U + "/main/MainNavigationTransition.kt"
    rel = os.path.relpath(p, APP)
    src = read(p)
    if "MochiMotions" not in src and "MochiRoundedRectangle" not in src:
        print("PRUNE_13: " + rel + " 已迁移，跳过")
        return
    src = drop(src, [[
        "import ui.feice.mochi.anim.MochiMotions",
        "import ui.feice.mochi.shape.MochiRoundedRectangle",
    ]], rel, warn)
    src = insert_after(
        src,
        "import androidx.compose.foundation.layout.Box",
        ["import androidx.compose.foundation.shape.RoundedCornerShape"],
        rel,
        warn,
    )
    src = insert_after(src, "import kotlin.math.abs", ["import kotlin.math.pow"], rel, warn)
    src = replace_block(
        src,
        ["if (step == 0) RectangleShape else MochiRoundedRectangle((step / 2f).dp)"],
        ["    if (step == 0) RectangleShape else RoundedCornerShape((step / 2f).dp)"],
        rel,
        warn,
    )
    src = replace_block(
        src,
        ["stiffness = MochiMotions.stiffnessFor(SidePushResponseSeconds),"],
        ["            stiffness = SidePushStiffness,"],
        rel,
        warn,
    )
    src = insert_after(
        src,
        "private const val SidePushResponseSeconds = 0.46f",
        [
            "// 临界阻尼下把「响应时长」换算成弹簧刚度：ω = 2π / response，k = ω²。",
            "private val SidePushStiffness = (2.0 * Math.PI / SidePushResponseSeconds).pow(2).toFloat()",
        ],
        rel,
        warn,
    )
    write(p, src)


# ---------------------------------------------------------------- 3) AnimatedText
ANIMATED_HELPERS = NL.join([
    "/** 文本切换动效：Mochi 的模糊交叉已删，改用 M3 的 fade + scale。 */",
    "private class TextMotionSpec(val initialScale: Float, val durationMillis: Int)",
    "",
    "private fun TextAnimationLevel.motionSpec(): TextMotionSpec? = when (this) {",
    "    TextAnimationLevel.Off, TextAnimationLevel.Slide -> null",
    "    TextAnimationLevel.Subtle -> TextMotionSpec(initialScale = 0.98f, durationMillis = 140)",
    "    TextAnimationLevel.Standard -> TextMotionSpec(initialScale = 0.95f, durationMillis = 180)",
    "    TextAnimationLevel.Strong -> TextMotionSpec(initialScale = 0.88f, durationMillis = 240)",
    "}",
    "",
    "@Composable",
    "private fun AnimatedTextReplacement(",
    "    text: String,",
    "    level: TextAnimationLevel,",
    "    motion: TextMotionSpec?,",
    "    modifier: Modifier = Modifier,",
    "    direction: Int = 0,",
    "    alignment: Alignment = Alignment.CenterStart,",
    "    content: @Composable (String) -> Unit,",
    ") {",
    "    when {",
    "        level == TextAnimationLevel.Off -> Box(modifier, contentAlignment = alignment) { content(text) }",
    "        motion != null -> AnimatedContent(",
    "            targetState = text,",
    "            modifier = modifier,",
    "            contentAlignment = alignment,",
    "            transitionSpec = {",
    "                (fadeIn(tween(motion.durationMillis)) +",
    "                    scaleIn(tween(motion.durationMillis), initialScale = motion.initialScale))",
    "                    .togetherWith(",
    "                        fadeOut(tween(motion.durationMillis / 2)) +",
    "                            scaleOut(tween(motion.durationMillis / 2), targetScale = motion.initialScale)",
    "                    )",
    "            },",
    '            label = "TextMotion",',
    "        ) { content(it) }",
    "        else -> AnimatedContent(",
    "            targetState = text,",
    "            modifier = modifier,",
    "            contentAlignment = alignment,",
    "            transitionSpec = {",
    "                slideInVertically { it } togetherWith slideOutVertically { -it }",
    "            },",
    '            label = "TextSlide",',
    "        ) { content(it) }",
    "    }",
    "}",
    "",
    "",
])


def do_animated_text(warn):
    p = C + "/text/AnimatedText.kt"
    rel = os.path.relpath(p, APP)
    src = read(p)
    if "private fun TextAnimationLevel.blurTransition(" not in src:
        print("PRUNE_13: " + rel + " 已迁移，跳过")
        return
    src = drop(src, [[
        "import ui.feice.mochi.effect.content.MochiBlurCrossfade",
        "import ui.feice.mochi.effect.content.MochiBlurTransition",
        "import ui.feice.mochi.effect.content.MochiBlurTransitions",
    ]], rel, warn)
    src = insert_before(
        src,
        "import androidx.compose.animation.fadeIn",
        ["import androidx.compose.animation.core.tween"],
        rel,
        warn,
    )
    src = insert_after(
        src,
        "import androidx.compose.animation.fadeOut",
        [
            "import androidx.compose.animation.scaleIn",
            "import androidx.compose.animation.scaleOut",
        ],
        rel,
        warn,
    )
    src = replace_block(
        src,
        ["val transition = remember(level) { level.blurTransition(MochiBlurTransitions.Counter) }"],
        ["    val motion = level.motionSpec()"],
        rel,
        warn,
    )
    src = replace_block(
        src,
        ["val transition = remember(level) { level.blurTransition(MochiBlurTransitions.Replace) }"],
        ["    val motion = level.motionSpec()"],
        rel,
        warn,
    )
    src = replace_block(
        src,
        ["transition = transition,"],
        ["                motion = motion,"],
        rel,
        warn,
    )
    src = replace_block(
        src,
        ["transition = transition,"],
        ["        motion = motion,"],
        rel,
        warn,
    )

    start = src.index("private fun TextAnimationLevel.blurTransition(")
    end = src.index("@Composable" + NL + "fun AdaptiveAnimatedText(")
    src = src[:start] + ANIMATED_HELPERS + src[end:]
    write(p, src)


def run():
    warn = []
    do_navigation_transition(warn)
    do_animated_text(warn)
    for w in warn:
        print("PRUNE_WARN 13: " + w)
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch13/9l6f): 拆掉横划顶栏与最后的引擎界面胶水"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])


if __name__ == "__main__":
    sys.exit(run())
