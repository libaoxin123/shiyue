#!/usr/bin/env python3
"""回滚批次 9j：把 9j 正则裁剪改过的文件还原为 9i 基线（da4ed10eb）。

原因：9j 的 if/else 常量折叠在多处误判语句边界（把具名参数的尾随逗号当成续行、
把 if 表达式压成裸 null 导致 Nothing? 类型推导失败），连续三次构建失败。
为保证仓库始终可用，先把 9j 整体撤回；后续 UI 引擎收敛改为逐文件整写，不再用通用正则。

幂等：与基线一致时打印 PRUNE_SAME；CI 里通过 raw.githubusercontent 拉取基线文件（无需完整历史）。
"""
import subprocess
import sys
import urllib.request

BASE = "da4ed10eb"
RAW = "https://raw.githubusercontent.com/libaoxin123/shiyue/" + BASE + "/%s"

FILES = [
    "app/src/main/java/io/legado/app/feature/about/ThirdPartyLicensesScreen.kt",
    "app/src/main/java/io/legado/app/feature/settings/search/SettingsSearchScreen.kt",
    "app/src/main/java/io/legado/app/ui/book/info/BookInfoScreen.kt",
    "app/src/main/java/io/legado/app/ui/book/manage/BookshelfManageScreen.kt",
    "app/src/main/java/io/legado/app/ui/book/read/ReadBookRouteScreen.kt",
    "app/src/main/java/io/legado/app/ui/book/read/ReaderSelectionMenuSurface.kt",
    "app/src/main/java/io/legado/app/ui/book/read/sheet/ReaderMoreActionsSheet.kt",
    "app/src/main/java/io/legado/app/ui/book/readaloud/ReadAloudBarCapsule.kt",
    "app/src/main/java/io/legado/app/ui/config/themeConfig/ThemeConfigScreen.kt",
    "app/src/main/java/io/legado/app/ui/main/MainScreen.kt",
    "app/src/main/java/io/legado/app/ui/theme/hazeStyle/HazeLegado.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/AccentColorButton.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/AppFloatingActionButton.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/AppSearchBar.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/AppTextField.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/FloatingBottomBar.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/SearchBar.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/SelectionBottomBar.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/SplicedColumnGroup.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/ValueStepper.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/card/GlassCard.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/card/SelectionItemCard.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/card/SettingCard.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/coui/AppVerticalOverscroll.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/icon/AppIcon.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/menuItem/RoundDropdownMenu.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/modalBottomSheet/AppModalBottomSheet.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/navigation/AppNavigationBar.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/progressIndicator/AppCircularProgressIndicator.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/settingItem/CompactSettingItems.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/settingItem/ListSettingItem.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/settingItem/SwitchSettingItem.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/settingItem/TinySettingItems.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/tabRow/AppTabRow.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/tabRow/CardTabRow.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/text/AppText.kt",
    "app/src/main/java/io/legado/app/ui/widget/components/text/MarkdownBlock.kt"
]


def fetch(path):
    url = RAW % path
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read().decode("utf-8")


def main() -> int:
    changed = 0
    for path in FILES:
        try:
            with open(path, encoding="utf-8") as fh:
                cur = fh.read()
        except FileNotFoundError:
            cur = None
        want = fetch(path)
        if cur == want:
            continue
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(want)
        changed += 1
    if not changed:
        print("PRUNE_SAME revert-9j: 已回滚到 9i 基线")
        return 0
    print(f"PRUNE_REVERT 9j: 还原 {changed} 个文件到 9i 基线")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "revert(batch9j): 撤回正则折叠，还原为 9i 基线"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
