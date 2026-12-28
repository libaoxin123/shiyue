#!/usr/bin/env python3
"""拾阅裁剪补丁：确定性、可反复执行。

流程：
1. 受管文件先从上游基线 commit 还原（/tmp 缓存），保证每轮从干净状态重放；
2. 按 OPS 逐条删除「行首调用块」：
   - start_token 前只能是空白（防止误命中 `fun Setting(` / `SearchableSetting(` 这类声明或子串）；
   - start_token 后必须紧跟 `(`；
   - 括号配对找调用尾，若紧跟 `{ ... }` 尾随 lambda 则一并吃掉；
   - 块内容必须包含 must_contain；
3. 有 diff 则在 CI 内提交回 main。
"""
import pathlib
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
UPSTREAM = "HapeLee/legado-with-MD3"
UPSTREAM_SHA = "0fa3bcb6c3cdbf63093fe3776b52d5140bb2cab1"
CACHE = pathlib.Path("/tmp/shiyue-baseline")

BASE = "app/src/main/java/io/legado/app/"
SETTINGS = BASE + "ui/config/ConfigNavScreen.kt"
MY = BASE + "ui/main/my/MyScreen.kt"
THEME = BASE + "ui/config/themeConfig/ThemeConfigScreen.kt"
READ = BASE + "ui/config/readConfig/ReadConfigScreen.kt"
OTHER = BASE + "ui/config/otherConfig/OtherConfigScreen.kt"
COVER = BASE + "ui/config/coverConfig/CoverConfigScreen.kt"
DOWNLOAD = BASE + "ui/config/downloadCacheConfig/DownloadCacheConfigScreen.kt"
BACKUP = BASE + "ui/config/backupConfig/BackupConfigScreen.kt"
PRIVATE = BASE + "ui/config/privateConfig/PrivateConfigScreen.kt"
MANGA = BASE + "feature/settings/manga/MangaConfigScreen.kt"


def _skip_string(text: str, i: int) -> int:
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
        line_start = text.rfind("\n", 0, idx) + 1
        if text[line_start:idx].strip() != "":
            search_from = idx + 1
            continue
        open_idx = idx + len(start_token)
        while open_idx < len(text) and text[open_idx] in " \t":
            open_idx += 1
        if open_idx >= len(text) or text[open_idx] != "(":
            search_from = idx + 1
            continue
        end = _match_pair(text, open_idx)
        if end == -1:
            return None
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


def restore(relpath: str) -> str:
    dest = ROOT / relpath
    cached = CACHE / relpath
    if not cached.is_file():
        cached.parent.mkdir(parents=True, exist_ok=True)
        url = f"https://raw.githubusercontent.com/{UPSTREAM}/{UPSTREAM_SHA}/{relpath}"
        with urllib.request.urlopen(url, timeout=60) as resp:
            cached.write_bytes(resp.read())
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(cached.read_bytes())
    return f"BASE  restored       {relpath}"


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


OPS = [
    # === 第 1 轮：入口精简（设置首页 / 我的页面）===
    (SETTINGS, "ClickableSettingItem", "onNavigateToReadAloud"),
    (SETTINGS, "ClickableSettingItem", "onNavigateToAi"),
    (SETTINGS, "ClickableSettingItem", "onNavigateToTranslation"),
    (SETTINGS, "ClickableSettingItem", "onNavigateToLab"),
    (SETTINGS, "ClickableSettingItem", "onNavigateToBubble"),
    (MY, "ClickableSettingItem", "onNavigateToChat"),
    (MY, "SplicedColumnGroup", "WebServiceSettingBlock"),
]

# === 第 2 轮：主题拆成单一 Material 3 ===
for key in [
    "theme-top-bar",
    "theme-home-navigation",
    "theme-layout-motion",
    "theme-cards-lists",
    "theme-book-details",
]:
    OPS.append((THEME, "item", f'"{key}"'))

for key in [
    "theme.compose_engine",
    "theme.eink_global_mode",
    "theme.hyper_os4_components",
    "theme.miuix_monet",
    "theme.theme_pack",
    "theme.change_icon",
    "theme.background_image",
    "theme.text_animation_level",
]:
    OPS.append((THEME, "SearchableSetting", f'"{key}"'))

# === 第 2 轮：阅读设置只留排版与翻页主干 ===
for key in [
    "KeepLight", "HideNavigationBar", "DisplayCutouts", "ChangeAllSources",
    "BottomJustify", "SpecialStyle", "BrightnessPosition", "MouseWheel",
    "VolumeKeysWhilePlaying", "LongPressKeys", "TouchSlop", "SliderVibration",
    "TocSplitLength", "AutoChangeSource", "ThemeReminder", "ReadingAnchor",
    "AloudDetachReminder", "SelectText", "ScrollAnimation", "ImageClick",
    "DisableBack", "TitleAddition",
]:
    OPS.append((READ, "Setting", f"ReadSetting.{key}"))

# === 第 3 轮：其他 / 封面 / 下载 / 备份 / 隐私 / 漫画 ===
for file, keys in [
    (OTHER, [
        "other.update_to_variant_title", "other.update_endpoint_title",
        "other.auto_check_update_on_start_title", "other.web_service_auto_start",
        "other.pt_auto_refresh", "other.pt_default_read", "other.book_tree_uri_t",
        "other.media_button_on_exit_title", "other.read_aloud_by_media_button_title",
        "other.ignore_audio_focus_title", "other.anti_alias",
        "other.show_add_to_shelf_alert_title", "other.background_battery_optimization_title",
        "other.web_service_wake_lock", "other.source_edit_text_max_line",
    ]),
    (COVER, [
        "cover.network_book_badge_setting", "cover.cover_info_orientation",
        "cover.default_color", "cover.cover_show_stroke",
        "cover.text_color.day", "cover.text_shadow_color.day",
        "cover.cover_show_name.day", "cover.cover_show_author.day",
        "cover.text_color.night", "cover.text_shadow_color.night",
        "cover.cover_show_name.night", "cover.cover_show_author.night",
    ]),
    (DOWNLOAD, [
        "download.pre_download", "download.pre_download_prev",
        "download.cache_book_threads_num_title", "download.image_retain_number",
        "download.shrink_database", "download.cache_maintenance_title",
    ]),
    (BACKUP, [
        "backup.webdav_device_name", "backup.test_sync_t", "backup.sync_book_progress_t",
        "backup.sync_book_progress_plus_t", "backup.auto_check_new_backup_t",
        "backup.backup_sync_mode", "backup.backup_path", "backup.restore_ignore",
        "backup.backup_ignore", "backup.menu_import_old_version", "backup.only_latest_backup_t",
    ]),
    (PRIVATE, [
        "private.private_verify_on_enter_group", "private.private_verify_on_open_book",
        "private.private_verify_on_app_start", "private.private_unlock_scope_title",
        "private.private_background_grace_title", "private.notification_permission",
        "private.background_permission", "private.firebase_enable_title",
    ]),
    (MANGA, [
        "manga.manga_config_default_padding", "manga.manga_reader_wide_page",
        "manga.manga_reader_zoom_start", "manga.manga_reader_double_page_cover_single",
        "manga.manga_reader_double_page_shift", "manga.manga_reader_long_press_save",
        "manga.manga_reader_reverse_volume", "manga.manga_reader_auto_speed",
        "manga.manga_reader_scroll_animation", "manga.manga_reader_image_fade",
        "manga.background_color", "manga.manga_reader_eink",
        "manga.manga_reader_eink_threshold", "manga.manga_reader_auto_offline_cache",
        "manga.pre_download", "manga.pre_download_prev", "manga.download_cache_config",
        "manga.manga_translation_automatic_global", "manga.ai_config",
    ]),
]:
    for key in keys:
        OPS.append((file, "SearchableSetting", f'"{key}"'))


def main() -> int:
    managed = sorted({relpath for relpath, _, _ in OPS})
    for relpath in managed:
        print(restore(relpath))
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
    subprocess.run(["git", "commit", "-m", "prune: 设置项收敛到 90 以内"], cwd=ROOT, check=True)
    subprocess.run(["git", "pull", "--rebase", "origin", "main"], cwd=ROOT, check=False)
    subprocess.run(["git", "push", "origin", "HEAD:main"], cwd=ROOT, check=False)
    print("-- 已提交并推送")
    return 0


if __name__ == "__main__":
    sys.exit(main())
