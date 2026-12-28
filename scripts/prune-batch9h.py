#!/usr/bin/env python3
"""批次 9h：全仓语句级 when(composeEngine) 收敛。

复用 prune-batch9g.py 里的解析/裁剪函数，把 40 个组件文件的
`when (composeEngine) { ... }` 只留 Material 分支，并清掉引擎相关无用 import。
"""
import importlib.util
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("g9", os.path.join(HERE, "prune-batch9g.py"))
g9 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g9)

BASE = g9.BASE
FILES = [
    "base/BaseComposeActivity.kt",
    "ui/about/AboutScreen.kt",
    "ui/book/search/SearchScreen.kt",
    "ui/widget/components/AppFloatingActionButton.kt",
    "ui/widget/components/AppPullToRefresh.kt",
    "ui/widget/components/AppRadioButtom.kt",
    "ui/widget/components/AppScaffold.kt",
    "ui/widget/components/AppSlider.kt",
    "ui/widget/components/AppTextField.kt",
    "ui/widget/components/AppVerticalSlider.kt",
    "ui/widget/components/GlassDefaults.kt",
    "ui/widget/components/SelectionBottomBar.kt",
    "ui/widget/components/SplicedColumnGroup.kt",
    "ui/widget/components/alert/AppAlertDialog.kt",
    "ui/widget/components/button/ActionChip.kt",
    "ui/widget/components/button/AppIconButton.kt",
    "ui/widget/components/button/ConfirmDismissButtonsRow.kt",
    "ui/widget/components/button/ToggleChip.kt",
    "ui/widget/components/card/SelectionItemCard.kt",
    "ui/widget/components/card/SettingCard.kt",
    "ui/widget/components/divider/PillDivider.kt",
    "ui/widget/components/menu/AppActionMenu.kt",
    "ui/widget/components/menu/AppAnchoredPanel.kt",
    "ui/widget/components/menu/AppChoiceDropdown.kt",
    "ui/widget/components/menuItem/RoundDropdownMenu.kt",
    "ui/widget/components/menuItem/RoundDropdownMenuItem.kt",
    "ui/widget/components/modalBottomSheet/AppModalBottomSheet.kt",
    "ui/widget/components/navigation/AppNavigationBar.kt",
    "ui/widget/components/progressIndicator/AppCircularProgressIndicator.kt",
    "ui/widget/components/progressIndicator/AppContainedLoadingIndicator.kt",
    "ui/widget/components/progressIndicator/AppLinearProgressIndicator.kt",
    "ui/widget/components/settingItem/ClickableSettingItem.kt",
    "ui/widget/components/settingItem/CompactSettingItems.kt",
    "ui/widget/components/settingItem/InputSettingItem.kt",
    "ui/widget/components/settingItem/ListSettingItem.kt",
    "ui/widget/components/settingItem/SliderSettingItem.kt",
    "ui/widget/components/settingItem/SwitchSettingItem.kt",
    "ui/widget/components/tabRow/AppTabRow.kt",
    "ui/widget/components/tabRow/AppTabRowIconButton.kt",
    "ui/widget/components/title/SmallTitle.kt",
]


def main() -> int:
    log = []
    changed = []
    for rel in FILES:
        path = os.path.join(BASE, rel)
        if not os.path.exists(path):
            log.append(f"PRUNE_WARN 9h: 缺文件 {rel}")
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if "ComposeEngine" not in text:
            continue
        new, n = g9.prune_when(text, log)
        new = g9.unwrap_single_when(new, log)
        new, dropped = g9.drop_unused_engine_val(new)
        new, unused_imports = g9.drop_unused_imports(new)
        if unused_imports:
            log.append(f"PRUNE_9H import: {rel} 清掉 {unused_imports} 条")
        if n or dropped:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
            changed.append(f"{rel}({n}段" + (f"/{dropped}变量" if dropped else "") + ")")
    for line in log:
        print(line)
    if not changed:
        print("PRUNE_SAME 9h: 全仓 when(composeEngine) 已收敛")
        return 0
    print(f"PRUNE_9H: {len(changed)} 个文件")
    for c in changed:
        print("  - " + c)
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m",
                    "prune(batch9h): 全仓 when(composeEngine) 只留 Material 分支"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
