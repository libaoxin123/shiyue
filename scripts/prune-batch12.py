#!/usr/bin/env python3
"""批次 12（9l6e）：清掉引擎组件的死分支。

9k 把 `ComposeEngine` 收敛成只剩 Material 之后，仓库里还留着一批 `if (false) {...}`
的 Oxygen / COUI / Mochi 分支和永远走不到的辅助函数。本批次一次性清掉：

- `if (false) { Oxygen…; return }` 的整块（AppTextField 两处、AppNavigationBar、
  SplicedColumnGroup、GlassCard、ValueStepper、SwitchSettingItem）；
- `if (false) X else Y` 表达式折叠成 Y（GlassCard 圆角、AppIcon 默认色、AppText 两处、
  HazeLegado 四处默认底色、TinySettingItems 两处形状、AppCircularProgressIndicator 线宽、
  AppTextField 两处底色、ReaderMoreActionsSheet 的 scrollModifier、SettingCard 的假分组）；
- `AccentColorButton` 的 `useMochi = false` 分支、`AppContentColor` 里 Mochi/Oxygen 的 provides；
- `SplicedColumnGroup` 重写为纯 M3（删 COUI/Mochi 两套分组外观、CouiGroupDivider、
  LocalMochiSettingsGroup / LocalCouiSettingsGroup）；`SettingItem` 里指向它们的两处也落地为 false；
- `AppVerticalOverscroll` 直接返回 `rememberOverscrollEffect()` / `verticalScroll`；
- 删除零引用文件：coui/CouiPageBackdrop.kt、coui/CouiFloatingCapsule.kt、
  mochi/MochiNavigationBar.kt、theme/MochiOverlayBackdrop.kt。

miuix 仍作为视觉层保留，因此 `top.yukonga.miuix.*` 的 import 不动。
"""
import os
import re
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
C = APP + "/ui/widget/components"

NEW_SPLICED = '''package io.legado.app.ui.widget.components

import androidx.compose.animation.animateContentSize
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.compositionLocalOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.unit.dp
import io.legado.app.ui.theme.LocalAppUiConfiguration
import io.legado.app.ui.widget.components.divider.SettingItemDivider
import io.legado.app.ui.widget.components.title.AdaptiveTitle

val LocalSplicedColumnGroupState = compositionLocalOf { SplicedColumnGroupState(
    enableItemDivider = false,
    currentIndex = { 0 },
    incrementIndex = { }
) }

data class SplicedColumnGroupState(
    val enableItemDivider: Boolean,
    val currentIndex: () -> Int,
    val incrementIndex: () -> Unit
)

@Composable
fun SplicedColumnGroup(
    modifier: Modifier = Modifier,
    title: String = "",
    items: @Composable ColumnScope.() -> Unit,
) {
    val themeSettings = LocalAppUiConfiguration.current.theme
    val enableItemDivider = themeSettings.enableItemDivider
    val cornerRadius = when {
        themeSettings.disableSplicedColumnGroupCornerRadius -> 0.dp
        themeSettings.overrideBaseCardCornerRadius -> themeSettings.baseCardCornerRadius.dp
        else -> 16.dp
    }
    // 组内序号只在同一轮组合里被读写，所以用普通持有者：换成 mutableStateOf 会让每轮组合都
    // 重新失效别的作用域，画面不变却持续重组。
    val currentIndex = remember { IntArray(1) }

    val groupState = remember(enableItemDivider) {
        SplicedColumnGroupState(
            enableItemDivider = enableItemDivider,
            currentIndex = { currentIndex[0] },
            incrementIndex = { currentIndex[0]++ }
        )
    }

    Column(modifier = modifier.padding(top = 8.dp, bottom = 8.dp)) {
        if (title.isNotEmpty()) {
            AdaptiveTitle(
                text = title,
                modifier = Modifier.padding(start = 16.dp, bottom = 8.dp)
            )
        }

        CompositionLocalProvider(LocalSplicedColumnGroupState provides groupState) {
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .animateContentSize()
                    .clip(RoundedCornerShape(cornerRadius))
            ) {
                Spacer(
                    modifier = Modifier
                        .matchParentSize()
                        .appContainerBackground(AppContainerBackgroundType.Large)
                )
                Column(
                    modifier = Modifier.fillMaxWidth(),
                    verticalArrangement = Arrangement.spacedBy(2.dp)
                ) {
                    currentIndex[0] = 0
                    items()
                }
            }
        }
    }
}

@Composable
fun SplicedColumnDivider() {
    val groupState = LocalSplicedColumnGroupState.current
    if (groupState.enableItemDivider && groupState.currentIndex() > 0) SettingItemDivider()
    groupState.incrementIndex()
}

@Composable
fun SettingItemWithDivider(
    modifier: Modifier = Modifier,
    content: @Composable ColumnScope.() -> Unit
) {
    val groupState = LocalSplicedColumnGroupState.current
    if (groupState.enableItemDivider && groupState.currentIndex() > 0) SettingItemDivider()
    Column(modifier = modifier.fillMaxWidth()) {
        groupState.incrementIndex()
        content()
    }
}
'''

NEW_OVERSCROLL = '''package io.legado.app.ui.widget.components.coui

import androidx.compose.foundation.OverscrollEffect
import androidx.compose.foundation.ScrollState
import androidx.compose.foundation.rememberOverscrollEffect
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier

@Composable
internal fun rememberAppVerticalOverscrollEffect(): OverscrollEffect? = rememberOverscrollEffect()

@Composable
internal fun Modifier.appVerticalScroll(state: ScrollState, enabled: Boolean = true): Modifier =
    verticalScroll(state, enabled = enabled)
'''

DELETE_FILES = [
    C + "/coui/CouiPageBackdrop.kt",
    C + "/coui/CouiFloatingCapsule.kt",
    C + "/mochi/MochiNavigationBar.kt",
    APP + "/ui/theme/MochiOverlayBackdrop.kt",
]


def find_brace_end(s, start):
    """从 start（指向 '{'）返回匹配 '}' 的下标，忽略字符串字面量内的花括号。"""
    depth = 0
    i = start
    in_str = None
    while i < len(s):
        ch = s[i]
        if in_str:
            if ch == "\\\\":
                i += 2
                continue
            if ch == in_str:
                in_str = None
        elif ch in "\"'":
            in_str = ch
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError("unbalanced braces")


def strip_false_blocks(text):
    """删掉 `if (false) { ... }` 死分支，覆盖三种写法：

    - 语句块 `if (false) { ...; return }` → 整行删；
    - 表达式 `X = if (false) {A} else {B}` → `X = B`；
    - 表达式 `X = if (false) {A} else B`（else 后是单行表达式）→ `X = B`。

    返回 (新文本, 改动数)。
    """
    n_changed = 0
    while True:
        m = re.search(r"if \(false\) \{", text)
        if not m:
            break
        brace = text.index("{", m.start())
        end = find_brace_end(text, brace)
        rest = text[end + 1:]
        else_m = re.match(r"[ \t]*else[ \t]*", rest)
        if else_m:
            after = end + 1 + else_m.end()
            if text[after] == "{":
                eend = find_brace_end(text, after)
                body = text[after + 1:eend]
                else_end = eend + 1
            else:
                nl = text.find("\n", after)
                body = text[after:] if nl == -1 else text[after:nl]
                else_end = nl if nl != -1 else len(text)
            body = body.strip("\n")
            lines = body.split("\n")
            first = next((l for l in lines if l.strip()), "")
            indent = len(first) - len(first.lstrip())
            lines = [l[indent:] if len(l) >= indent else l for l in lines]
            text = text[:m.start()] + "\n".join(lines).strip() + text[else_end:]
        else:
            line_start = text.rfind("\n", 0, m.start()) + 1
            if text[line_start:m.start()].strip() != "":
                raise ValueError("无法判定死分支形态: " + repr(text[m.start():m.start() + 120]))
            tail_nl = text.find("\n", end)
            text = text[:line_start] + text[tail_nl + 1:]
        n_changed += 1
    return text, n_changed


IMPORTS_TO_DROP = (
    "import io.oxygenx.",
    "import com.itos.coui.",
    "import ui.feice.mochi.",
)


def clean_imports(text):
    out = []
    for line in text.split("\n"):
        if any(line.startswith(p) for p in IMPORTS_TO_DROP):
            continue
        out.append(line)
    return "\n".join(out)


def main():
    warn = []
    changed = 0

    # 1) 整文件重写
    open(C + "/SplicedColumnGroup.kt", "w", encoding="utf-8").write(NEW_SPLICED)
    open(C + "/coui/AppVerticalOverscroll.kt", "w", encoding="utf-8").write(NEW_OVERSCROLL)
    changed += 2

    # 2) 删除零引用文件
    for f in DELETE_FILES:
        if os.path.exists(f):
            os.remove(f)
            changed += 1

    # 3) 删 `if (false) { ... }` 块 / 折 else 分支
    targets = [
        C + "/AppTextField.kt",
        C + "/ValueStepper.kt",
        C + "/card/GlassCard.kt",
        C + "/navigation/AppNavigationBar.kt",
        C + "/settingItem/SwitchSettingItem.kt",
        C + "/settingItem/TinySettingItems.kt",
        C + "/text/AppText.kt",
        C + "/icon/AppIcon.kt",
        APP + "/ui/theme/hazeStyle/HazeLegado.kt",
        APP + "/ui/widget/components/card/SettingCard.kt",
        APP + "/ui/book/read/sheet/ReaderMoreActionsSheet.kt",
    ]
    for path in targets:
        if not os.path.exists(path):
            warn.append(f"缺文件 {path}")
            continue
        src = open(path, encoding="utf-8").read()
        new, n = strip_false_blocks(src)
        if n:
            new = clean_imports(new)
            open(path, "w", encoding="utf-8").write(new)
            changed += n
            print(f"PRUNE_12: {os.path.relpath(path, APP)} 清死分支 {n} 处")

    # 4) 单点替换：AccentColorButton 的 useMochi 死分支、AppContentColor 的 provides、
    #    AppCircularProgressIndicator 的默认线宽、SettingItem / SettingCard 的假分组判断
    accent = C + "/AccentColorButton.kt"
    src = open(accent, encoding="utf-8").read()
    old = """    val useMochi = false
    val shape = if (useMochi) MochiRoundedRectangle(12.dp) else RoundedCornerShape(32.dp)
    val label = stringResource(R.string.select_color)
    Box(
        modifier = modifier
            .size(width = 36.dp, height = 36.dp)
            .then(if (useMochi && enabled) Modifier.mochiPressDeform() else Modifier)
"""
    new = """    val shape = RoundedCornerShape(32.dp)
    val label = stringResource(R.string.select_color)
    Box(
        modifier = modifier
            .size(width = 36.dp, height = 36.dp)
"""
    if old in src:
        src = src.replace(old, new, 1)
    else:
        warn.append("AccentColorButton 未找到 useMochi 段")
    src = clean_imports(src)
    open(accent, "w", encoding="utf-8").write(src)

    content_color = APP + "/ui/theme/AppContentColor.kt"
    src = open(content_color, encoding="utf-8").read()
    for line in (
        "import ui.feice.mochi.theme.LocalContentColor as MochiLocalContentColor\n",
        "import top.yukonga.miuix.kmp.theme.LocalContentColor as MiuixLocalContentColor\n",
        "        MiuixLocalContentColor provides contentColor,\n",
        "        MochiLocalContentColor provides contentColor,\n",
        "        io.oxygenx.theme.LocalContentColor provides contentColor,\n",
    ):
        if line not in src:
            warn.append(f"AppContentColor 未找到：{line.strip()}")
        src = src.replace(line, "", 1)
    open(content_color, "w", encoding="utf-8").write(src)

    prog = C + "/progressIndicator/AppCircularProgressIndicator.kt"
    src = open(prog, encoding="utf-8").read()
    old = "    strokeWidth: Dp = if (false) io.oxygenx.ui.feedback.ProgressDefaults.CircularStroke else 4.dp,\n"
    if old in src:
        src = src.replace(old, "    strokeWidth: Dp = 4.dp,\n", 1)
    else:
        warn.append("AppCircularProgressIndicator 未找到死默认值")
    open(prog, "w", encoding="utf-8").write(src)

    # SettingItem 里指向 LocalMochiSettingsGroup / LocalCouiSettingsGroup 的两行
    item = C + "/settingItem/SettingItem.kt"
    src = open(item, encoding="utf-8").read()
    old = """    val mochiGrouped = LocalMochiSettingsGroup.current
    val isCoui = false
    val grouped = mochiGrouped || (isCoui && LocalCouiSettingsGroup.current != null)
"""
    new = """    val isCoui = false
    val grouped = false
"""
    if old in src:
        src = src.replace(old, new, 1)
    else:
        warn.append("SettingItem 未找到分组判断段")
    for line in (
        "import io.legado.app.ui.widget.components.LocalMochiSettingsGroup\n",
        "import io.legado.app.ui.widget.components.LocalCouiSettingsGroup\n",
    ):
        src = src.replace(line, "", 1)
    open(item, "w", encoding="utf-8").write(src)

    # SettingCard 的假分组判断（`false && A || false && B`）连同其 return 整块删
    card = C + "/card/SettingCard.kt"
    src = open(card, encoding="utf-8").read()
    block_re = re.compile(
        r"    if \(false && LocalMochiSettingsGroup\.current \\|\|\n"
        r"        false && LocalCouiSettingsGroup\.current != null\n"
        r"    \) \{.*?\n    \}\n",
        re.S,
    )
    new_src, n = block_re.subn("", src, count=1)
    if n:
        src = new_src
        for line in (
            "import io.legado.app.ui.widget.components.LocalMochiSettingsGroup\n",
            "import io.legado.app.ui.widget.components.LocalCouiSettingsGroup\n",
        ):
            src = src.replace(line, "", 1)
        open(card, "w", encoding="utf-8").write(src)
        changed += 1
    else:
        warn.append("SettingCard 未找到假分组块")

    # 4b) 收尾清理：SwitchSettingItem 的触感残留、HazeLegado 的内联死分支、AppTextField 的死函数
    sw = C + "/settingItem/SwitchSettingItem.kt"
    src = open(sw, encoding="utf-8").read()
    for line in (
        "import androidx.compose.ui.platform.LocalView\n",
        "    val couiView = if (false) LocalView.current else null\n",
        "                couiView?.performCouiHapticFeedback(CouiHapticFeedback.Switch)\n",
        "    val composeEngine = LegadoTheme.composeEngine\n",
    ):
        if line not in src:
            warn.append(f"SwitchSettingItem 未找到：{line.strip()}")
        src = src.replace(line, "", 1)
    open(sw, "w", encoding="utf-8").write(src)

    haze = APP + "/ui/theme/hazeStyle/HazeLegado.kt"
    src = open(haze, encoding="utf-8").read()
    old = "if (false) MiuixTheme.colorScheme.surface else MaterialTheme.colorScheme.surface"
    if old in src:
        src = src.replace(old, "MaterialTheme.colorScheme.surface")
    else:
        warn.append("HazeLegado 未找到内联死分支")
    if "MiuixTheme" not in src.replace("import top.yukonga.miuix.kmp.theme.MiuixTheme\n", ""):
        src = src.replace("import top.yukonga.miuix.kmp.theme.MiuixTheme\n", "", 1)
    open(haze, "w", encoding="utf-8").write(src)

    tf = C + "/AppTextField.kt"
    src = open(tf, encoding="utf-8").read()
    fi = src.find("@Composable\nprivate fun oxygenFieldColors(")
    fj = src.find("@Composable\nprivate fun Modifier.oxygenInputSemantics(")
    if fi != -1 and fj != -1 and fi < fj:
        src = src[:fi] + src[fj:]
        open(tf, "w", encoding="utf-8").write(src)
    else:
        warn.append("AppTextField 未找到 oxygenFieldColors")

    # 5) 收尾核验：不该再有 if (false)，也不该再有引擎 import
    left = []
    for root, _, files in os.walk(APP):
        for name in files:
            if not name.endswith(".kt"):
                continue
            p = os.path.join(root, name)
            body = open(p, encoding="utf-8").read()
            if "if (false)" in body:
                left.append(os.path.relpath(p, APP) + " (if false)")
            if re.search(r"^import (io\.oxygenx|com\.itos\.coui|ui\.feice\.mochi)", body, re.M):
                left.append(os.path.relpath(p, APP) + " (engine import)")
    print("PRUNE_12: 残留 " + ("无" if not left else ", ".join(left)))

    for w in warn:
        print(f"PRUNE_WARN 12: {w}")
    print(
        f"PRUNE_12: 改动 {changed} 处；删除引擎死文件 {len(DELETE_FILES)} 个；"
        "SplicedColumnGroup / AppVerticalOverscroll 纯 M3 化"
    )

    subprocess.run(["git", "add", "-A"])
    subprocess.run(
        ["git", "commit", "-m", "prune(batch12/9l6e): 清掉 if (false) 引擎死分支与零引用组件"]
    )
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
