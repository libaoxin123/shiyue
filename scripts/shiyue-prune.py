#!/usr/bin/env python3
"""拾阅裁剪补丁：幂等、可反复执行。

每条操作用「调用块」定位：从 start_token 处的调用开始，括号配对找到调用尾；
如果后面紧跟 `{ ... }` 尾随 lambda，则一并吃掉。块内容包含 must_contain 才算命中，
命中则整块删除（含缩进与行尾换行）。找不到命中视为已裁剪。

用法：仓库根目录 `python3 scripts/shiyue-prune.py`（CI 内自动提交）。
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _skip_string(text: str, i: int) -> int:
    """i 指向开引号，返回闭合引号后一位。"""
    i += 1
    while i < len(text):
        if text[i] == "\\":
            i += 2
            continue
        if text[i] == '"':
            return i + 1
        i += 1
    return i


def _match_pair(text: str, i: int) -> int:
    """i 指向 ( 或 {，返回配对的右括号后一位。"""
    opener = text[i]
    closer = ")" if opener == "(" else "}"
    depth = 0
    while i < len(text):
        ch = text[i]
        if ch == '"':
            i = _skip_string(text, i)
            continue
        if ch == opener:
            depth += 1
        elif ch == closer:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return -1


def block_span(text: str, start_token: str, must_contain: str):
    search_from = 0
    while True:
        idx = text.find(start_token, search_from)
        if idx == -1:
            return None
        open_idx = text.find("(", idx)
        if open_idx == -1:
            return None
        end = _match_pair(text, open_idx)
        if end == -1:
            return None
        # 尾随 lambda：`Foo(...) { ... }`
        probe = end
        while probe < len(text) and text[probe] in " \t\r\n":
            probe += 1
        if probe < len(text) and text[probe] == "{":
            brace_end = _match_pair(text, probe)
            if brace_end != -1:
                end = brace_end
        if must_contain in text[idx:end]:
            return idx, end
        search_from = idx + 1


def drop_block(relpath: str, start_token: str, must_contain: str) -> str:
    path = ROOT / relpath
    if not path.is_file():
        return f"SKIP  missing        {relpath} :: {must_contain}"
    text = path.read_text(encoding="utf-8")
    span = block_span(text, start_token, must_contain)
    if span is None:
        return f"OK    already-pruned {relpath} :: {must_contain}"
    start, end = span
    line_start = text.rfind("\n", 0, start) + 1
    if text[line_start:start].strip() == "":
        start = line_start
    if end < len(text) and text[end] == "\n":
        end += 1
    path.write_text(text[:start] + text[end:], encoding="utf-8")
    return f"DONE  pruned         {relpath} :: {must_contain}"


SETTINGS = "app/src/main/java/io/legado/app/ui/config/ConfigNavScreen.kt"
MY = "app/src/main/java/io/legado/app/ui/main/my/MyScreen.kt"
THEME = "app/src/main/java/io/legado/app/ui/config/themeConfig/ThemeConfigScreen.kt"
READ = "app/src/main/java/io/legado/app/ui/config/readConfig/ReadConfigScreen.kt"

OPS = [
    # === 第 1 轮：入口精简（设置首页 / 我的页面）===
    (SETTINGS, "ClickableSettingItem(", "onNavigateToReadAloud"),
    (SETTINGS, "ClickableSettingItem(", "onNavigateToAi"),
    (SETTINGS, "ClickableSettingItem(", "onNavigateToTranslation"),
    (SETTINGS, "ClickableSettingItem(", "onNavigateToLab"),
    (SETTINGS, "ClickableSettingItem(", "onNavigateToBubble"),
    (MY, "ClickableSettingItem(", "onNavigateToChat"),
    (MY, "SplicedColumnGroup(", "WebServiceSettingBlock"),
]

# === 第 2 轮：主题设置压成一套 Material 3，去掉多引擎与卡片细调 ===
THEME_ITEMS = [
    "theme-top-bar",
    "theme-home-navigation",
    "theme-layout-motion",
    "theme-cards-lists",
    "theme-book-details",
]
THEME_KEYS = [
    "theme.compose_engine",
    "theme.eink_global_mode",
    "theme.hyper_os4_components",
    "theme.miuix_monet",
    "theme.theme_pack",
    "theme.change_icon",
    "theme.background_image",
    "theme.text_animation_level",
]
OPS += [(THEME, 'item("', k + '"') for k in THEME_ITEMS]
OPS += [(THEME, "SearchableSetting(", '"' + k + '"') for k in THEME_KEYS]

# === 第 2 轮：阅读设置只留排版与翻页主干 ===
READ_DROP = [
    "KeepLight", "HideNavigationBar", "DisplayCutouts", "ChangeAllSources",
    "BottomJustify", "SpecialStyle", "BrightnessPosition", "MouseWheel",
    "VolumeKeysWhilePlaying", "LongPressKeys", "TouchSlop", "SliderVibration",
    "TocSplitLength", "AutoChangeSource", "ThemeReminder", "ReadingAnchor",
    "AloudDetachReminder", "SelectText", "ScrollAnimation", "ImageClick",
    "DisableBack", "TitleAddition",
]
OPS += [(READ, "Setting(", f"ReadSetting.{k}") for k in READ_DROP]


def main() -> int:
    for relpath, token, must in OPS:
        print(drop_block(relpath, token, must))

    changed = subprocess.run(
        ["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.strip()
    if not changed:
        print("-- 无改动，跳过提交")
        return 0

    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], cwd=ROOT, check=True)
    subprocess.run(
        ["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(["git", "add", "-A"], cwd=ROOT, check=True)
    subprocess.run(["git", "commit", "-m", "prune: 设置项收敛（主题/阅读）"], cwd=ROOT, check=True)
    subprocess.run(["git", "pull", "--rebase", "origin", "main"], cwd=ROOT, check=False)
    subprocess.run(["git", "push", "origin", "HEAD:main"], cwd=ROOT, check=False)
    print("-- 已提交并推送")
    return 0


if __name__ == "__main__":
    sys.exit(main())
