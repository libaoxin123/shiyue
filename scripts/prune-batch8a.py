#!/usr/bin/env python3
"""拾阅批次 8a：设置项收敛（顶栏/底栏侧栏 + 导航区块）。

顶栏/底栏：16 行 → 2 行（元素模糊、显示导航栏）。
导航：4 行 → 1 行（导航可见性与排序）。
只删 UI 行，偏好字段与主题解析逻辑不动。
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
changed, warnings = [], []
BASE = "app/src/main/java/io/legado/app/"
TOPBOTTOM = BASE + "ui/config/themeConfig/TopBottomBarSettingsSection.kt"
NAVSECTION = BASE + "ui/config/themeConfig/MainNavigationSettingsSection.kt"

TOP_BOTTOM_NEW = '''package io.legado.app.ui.config.themeConfig

import androidx.compose.runtime.Composable
import androidx.compose.ui.res.stringResource
import io.legado.app.R
import io.legado.app.domain.model.settings.AppShellSettings
import io.legado.app.domain.model.settings.ThemeSettings
import io.legado.app.feature.settings.search.SearchableSetting
import io.legado.app.ui.theme.ThemeResolver
import io.legado.app.ui.widget.components.settingItem.SwitchSettingItem

/**
 * 拾阅：顶栏 / 底栏外观项已收敛。
 *
 * 只留「元素模糊」一个全局开关和「显示导航栏」。
 * 弹性顶栏、合并按钮、液态玻璃、渐进模糊、模糊半径、不透明度、
 * Pager 顶栏、悬浮底栏等纯外观微调全部删除——它们不改变任何阅读行为，
 * 却占掉了主题页一半的行数。
 */
@Composable
internal fun TopBarSettingsSection(
    theme: ThemeSettings,
    onIntent: (ThemeConfigIntent) -> Unit,
) {
    fun updateTheme(transform: (ThemeSettings) -> ThemeSettings) =
        onIntent(ThemeConfigIntent.UpdateTheme(transform))

    val nativeEffectsSupported = ThemeResolver.isBlurSupported()
    SearchableSetting("theme.is_blur_enable") {
        SwitchSettingItem(
            title = stringResource(R.string.is_blur_enable),
            checked = nativeEffectsSupported && theme.enableBlur,
            enabled = nativeEffectsSupported,
            onCheckedChange = { checked ->
                updateTheme { current -> current.copy(enableBlur = checked) }
            },
        )
    }
}

@Composable
internal fun BottomBarSettingsSection(
    appShell: AppShellSettings,
    theme: ThemeSettings,
    useNavigationRail: Boolean,
    onIntent: (ThemeConfigIntent) -> Unit,
    navigationAppearance: @Composable () -> Unit = {},
) {
    SearchableSetting("theme.show_bottom_nav") {
        SwitchSettingItem(
            title = stringResource(R.string.show_bottom_nav),
            description = stringResource(R.string.be_swiped),
            checked = appShell.showBottomView,
            onCheckedChange = { onIntent(ThemeConfigIntent.SetShowBottomView(it)) },
        )
    }
    if (!appShell.showBottomView) return
    navigationAppearance()
}
'''

p = ROOT / TOPBOTTOM
if "theme.use_flexible_top_bar" not in p.read_text(encoding="utf-8"):
    print("PRUNE_SAME top-bottom-bar: 已是目标状态")
else:
    p.write_text(TOP_BOTTOM_NEW, encoding="utf-8")
    print("PRUNE_REWRITE top-bottom-bar: 16 行 → 2 行")
    changed.append("top-bottom-bar")


def drop_block(text, start, stop, label, include_stop=False):
    lines = text.splitlines(True)
    si = None
    for i, line in enumerate(lines):
        if line.rstrip() == start.rstrip():
            si = i
            break
    if si is None:
        print(f"PRUNE_WARN {label}: 找不到起点")
        warnings.append(label)
        return text
    ei = None
    for k in range(si + 1, len(lines)):
        if lines[k].rstrip() == stop.rstrip():
            ei = k
            break
    if ei is None:
        print(f"PRUNE_WARN {label}: 找不到终点")
        warnings.append(label)
        return text
    end = ei + 1 if include_stop else ei
    print(f"PRUNE_BLOCK {label}: 删 {end - si} 行")
    del lines[si:end]
    return "".join(lines)


n = ROOT / NAVSECTION
src = n.read_text(encoding="utf-8")
out = src
out = drop_block(
    out,
    '        SearchableSetting("theme.default_home_page") {',
    '        SearchableSetting("theme.main_navigation_settings") {',
    "nav-default-home",
)
out = drop_block(
    out,
    "        navigationLayout {",
    "        }",
    "nav-label-icons",
    include_stop=True,
)
if out != src:
    n.write_text(out, encoding="utf-8")
    print("PRUNE_EDIT nav-section: 导航 4 行 → 1 行")
    changed.append("nav-section")
else:
    print("PRUNE_SAME nav-section: 已是目标状态")

print(f"PRUNE_SUMMARY 改动 {len(changed)} 处，warnings={warnings}")
if not changed:
    raise SystemExit(0)

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    ["git", "config", "user.email",
     "41898282+github-actions[bot]@users.noreply.github.com"],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(["git", "commit", "-m", "prune(batch8a): 主题页顶栏底栏与导航区块收敛"], check=True)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 8a 已提交")
