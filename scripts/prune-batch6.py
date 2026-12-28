#!/usr/bin/env python3
"""拾阅裁剪批次 6：移除漫画 AI 翻译（OCR + 修图 + 术语表 + 模型配置）。

删除 feature/manga/translation 下全部 14 个文件，并摘掉三处接线：
  1. 漫画阅读器（MangaReaderRouteScreen / Screen / Overlays / Sheets）：
     翻译 ViewModel、页脚翻译状态、菜单「翻译」按钮、长按页面的
     翻译/重绘/保存译文/清除译文四宫格，全部移除；
  2. 漫画设置页（MangaConfigScreen）：翻译分组与「进入后聚焦翻译」逻辑；
  3. 设置导航（MainNavGraph）：漫画设置里的翻译内容槽与阅读器跳设置回调。

保留：data/domain 层（MangaTranslationGateway / Repository / 实体），
避免 Room schema 与业务层连带；Page.translatedImageUrl 渲染路径不动
（没有翻译产物时它就是 null，不影响原图显示）。
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
changed, removed, warnings = [], [], []

BASE = "app/src/main/java/io/legado/app/"
MR = BASE + "ui/book/manga/MangaReaderRouteScreen.kt"
MS = BASE + "ui/book/manga/MangaReaderScreen.kt"
OV = BASE + "ui/book/manga/MangaReaderOverlays.kt"
SH = BASE + "ui/book/manga/MangaReaderSheets.kt"
CFG = BASE + "feature/settings/manga/MangaConfigScreen.kt"
NAV = BASE + "ui/main/MainNavGraph.kt"
KOIN = BASE + "di/appModule.kt"


def patch(path, fn, label):
    p = ROOT / path
    if not p.is_file():
        print(f"PRUNE_SKIP {label}: {path} 不存在")
        return
    src = p.read_text(encoding="utf-8")
    out = fn(src)
    if out is None:
        print(f"PRUNE_WARN {label}: 找不到锚点（由编译报错暴露）")
        warnings.append(label)
        return
    if out == src:
        print(f"PRUNE_SAME {label}: 已是目标状态")
        return
    p.write_text(out, encoding="utf-8")
    print(f"PRUNE_EDIT {label}")
    changed.append(label)


def drop_lines(src, start, stop, repl="", label=""):
    """按整行删除 [start, stop) 区间，start/stop 用去掉行尾空白后的精确文本匹配。"""
    lines = src.splitlines(True)
    si = None
    for i, line in enumerate(lines):
        if line.rstrip() == start.rstrip():
            si = i
            break
    if si is None:
        print(f"PRUNE_WARN {label}: 找不到起点")
        warnings.append(label)
        return src
    ei = None
    for k in range(si + 1, len(lines)):
        if lines[k].rstrip() == stop.rstrip():
            ei = k
            break
    if ei is None:
        print(f"PRUNE_WARN {label}: 找不到终点")
        warnings.append(label)
        return src
    if repl:
        lines[si:ei] = [repl]
    else:
        del lines[si:ei]
    print(f"PRUNE_BLOCK {label}: 删 {ei - si} 行")
    return "".join(lines)


# ---------- 漫画阅读路由 ----------
def patch_mr(src):
    out = src
    for imp in (
        "import io.legado.app.domain.model.manga.MangaTranslationPage\n",
        "import io.legado.app.feature.manga.translation.MangaTranslationIntent\n",
        "import io.legado.app.feature.manga.translation.MangaTranslationSheet\n",
        "import io.legado.app.feature.manga.translation.MangaTranslationStatus\n",
        "import io.legado.app.feature.manga.translation.MangaTranslationViewModel\n",
        "    onOpenMangaTranslationSettings: () -> Unit = {},\n",
    ):
        if imp in out:
            out = out.replace(imp, "", 1)
    out = drop_lines(
        out,
        '    val translationViewModel: MangaTranslationViewModel = koinViewModel(key = "manga-translation:$openRequestId")',
        "    val currentIsTopRoute by rememberUpdatedState(isTopRoute)",
        label="mr-translation-state",
    )
    out = out.replace(
        "val hasModalOverlay = state.activeSheet != null || state.activeDialog != null || translation.open",
        "val hasModalOverlay = state.activeSheet != null || state.activeDialog != null",
        1,
    )
    out = out.replace("        state = translatedState,", "        state = state,", 1)
    out = out.replace("        onOpenTranslation = openTranslation,\n", "", 1)
    out = drop_lines(
        out,
        "        onTranslatePage = if (!translation.loaded || translation.busy) null else { key, force ->",
        "        hazeState = if (useMenuHaze) menuHazeState else null,",
        label="mr-page-callbacks",
    )
    out = drop_lines(
        out,
        "        footerStatus = { if (isTopRoute) MangaTranslationStatus(",
        "    )",
        label="mr-footer",
    )
    out = out.replace("        ) },\n    )\n", "    )\n", 1)
    out = drop_lines(
        out,
        "    if (isTopRoute) {",
        "    if (state.activeSheet == MangaReaderSheet.Catalog && state.bookUrl.isNotEmpty()) {",
        label="mr-translate-sheet",
    )
    return out


patch(MR, patch_mr, "manga-route")


# ---------- 漫画阅读主界面 ----------
def patch_ms(src):
    out = src
    old_params = (
        "    onOpenTranslation: () -> Unit = {},\n"
        "    onTranslatePage: ((String, Boolean) -> Unit)? = null,\n"
        "    onClearTranslatedPage: ((String) -> Unit)? = null,\n"
        "    onRecomposePage: ((String) -> Unit)? = null,\n"
        "    canRecomposePage: (String) -> Boolean = { false },\n"
        "    hasTranslatedPage: (String) -> Boolean = { false },\n"
        "    onReselectBookDirectory: (() -> Unit)? = null,\n"
        "    footerStatus: @Composable () -> Unit = {},\n"
    )
    if old_params not in out:
        return None
    out = out.replace(
        old_params,
        "    onReselectBookDirectory: (() -> Unit)? = null,\n",
        1,
    )
    out = out.replace("                onOpenTranslation = onOpenTranslation,\n", "", 1)
    out = out.replace(
        "            MangaFooter(state) { if (!state.menuVisible) footerStatus() }",
        "            MangaFooter(state)",
        1,
    )
    out = drop_lines(
        out,
        "        MangaReaderPageActionsSheet(sheet.companionPageKey != null, onIntent,",
        "    if (state.activeSheet == MangaReaderSheet.ChangeSource) {",
        repl="        MangaReaderPageActionsSheet(sheet.companionPageKey != null, onIntent)\n    }\n",
        label="ms-page-actions",
    )
    return out


patch(MS, patch_ms, "manga-screen")


# ---------- 阅读菜单 ----------
def patch_ov(src):
    out = src
    for line in (
        "    onOpenTranslation: () -> Unit = {},\n",
        "    onOpenTranslation: () -> Unit,\n",
    ):
        out = out.replace(line, "")
    out = out.replace(
        "readingPageDescription, onOpenTranslation)", "readingPageDescription)", 1
    )
    out = out.replace(
        "readingPageDescription, hazeState, onOpenTranslation)",
        "readingPageDescription, hazeState)",
        1,
    )
    block = (
        "                                add(ReaderMenuAction(\n"
        "                                    Icons.Filled.Translate,\n"
        "                                    stringResource(R.string.manga_translation_title),\n"
        "                                    onClick = onOpenTranslation,\n"
        "                                ))\n"
    )
    if block in out:
        out = out.replace(block, "", 1)
        print("PRUNE_BLOCK ov: 菜单翻译按钮")
    else:
        print("PRUNE_WARN ov: 找不到菜单翻译按钮")
        warnings.append("ov-translate-action")
    if "onOpenTranslation" in out:
        print("PRUNE_WARN ov: 仍残留 onOpenTranslation")
        warnings.append("ov-residual")
    return out


patch(OV, patch_ov, "manga-overlays")


# ---------- 页面操作面板 ----------
def patch_sh(src):
    out = src
    params = (
        "    onTranslate: ((Boolean) -> Unit)? = null,\n"
        "    onSaveTranslation: (() -> Unit)? = null,\n"
        "    onClearTranslation: (() -> Unit)? = null,\n"
        "    onRecompose: (() -> Unit)? = null,\n"
        "    hasTranslation: Boolean = false,\n"
    )
    if params not in out:
        return None
    out = out.replace(params, "", 1)
    lines = out.splitlines(True)
    start = None
    for idx, line in enumerate(lines):
        if line == "                if (rowIndex == 0) {\n":
            start = idx
            break
    if start is None:
        print("PRUNE_WARN sh-translation-row: 找不到四宫格块")
        warnings.append("sh-translation-row")
        return out
    end = None
    for idx in range(start + 1, len(lines)):
        if lines[idx] == "                }\n":
            end = idx
            break
    if end is None:
        print("PRUNE_WARN sh-translation-row: 找不到块尾")
        warnings.append("sh-translation-row")
        return out
    print(f"PRUNE_BLOCK sh-translation-row: 删 {end - start + 1} 行")
    return "".join(l for i, l in enumerate(lines) if not (start <= i <= end))


patch(SH, patch_sh, "manga-sheets")


# ---------- 漫画设置页 ----------
def patch_cfg(src):
    out = src
    for line in (
        "    translationContent: @Composable () -> Unit = {},\n",
        "    startAtTranslation: Boolean = false,\n",
        "    translationReady: Boolean = true,\n",
    ):
        out = out.replace(line, "")
    out = out.replace(
        "        onBackClick, onOpenCacheSettings, translationContent, startAtTranslation, translationReady)",
        "        onBackClick, onOpenCacheSettings)",
        1,
    )
    out = drop_lines(
        out,
        "    var translationFocused by rememberSaveable { mutableStateOf(false) }",
        "    AppScaffold(modifier = Modifier.nestedScroll(scrollBehavior.nestedScrollConnection), topBar = {",
        label="cfg-translation-focus",
    )
    out = drop_lines(
        out,
        '            item("translation") {',
        '            state.error?.let { error -> item("error") {',
        label="cfg-translation-item",
    )
    if "private const val TranslationGroupIndex = 5\n" in out:
        out = out.replace("private const val TranslationGroupIndex = 5\n", "", 1)
    return out


patch(CFG, patch_cfg, "manga-config")


# ---------- 设置导航 ----------
def patch_nav(src):
    out = src
    for imp in (
        "import io.legado.app.feature.manga.translation.MangaTranslationGlobalSettingsContent\n",
        "import io.legado.app.feature.manga.translation.MangaTranslationIntent\n",
        "import io.legado.app.feature.manga.translation.MangaTranslationViewModel\n",
        "            startAtMangaTranslation = route.openTranslation,\n",
        "                onOpenMangaTranslationSettings = { pushRoute(MainRouteSettingsManga(openTranslation = true)) },\n",
        "    startAtMangaTranslation: Boolean = false,\n",
    ):
        if imp in out:
            out = out.replace(imp, "", 1)
    old = (
        '            val translationViewModel: MangaTranslationViewModel = koinViewModel(key = "manga-settings-translation")\n'
        "            val translation by translationViewModel.uiState.collectAsStateWithLifecycle()\n"
        "            LaunchedEffect(translationViewModel) { translationViewModel.onIntent(MangaTranslationIntent.BindGlobal) }\n"
    )
    if old in out:
        out = out.replace(old, "", 1)
        print("PRUNE_BLOCK nav: 漫画设置翻译 VM")
    else:
        print("PRUNE_WARN nav: 找不到漫画设置翻译 VM")
        warnings.append("nav-translation-vm")
    out = out.replace(
        "            MangaConfigRouteScreen(onBackClick = { onNavigateBack() },\n"
        "                translationContent = { MangaTranslationGlobalSettingsContent(translation, translationViewModel::onIntent) },\n"
        "                startAtTranslation = startAtMangaTranslation, translationReady = translation.loaded,\n"
        "                onOpenCacheSettings = { pushRoute(MainRouteSettingsDownloadCache) })",
        "            MangaConfigRouteScreen(onBackClick = { onNavigateBack() },\n"
        "                onOpenCacheSettings = { pushRoute(MainRouteSettingsDownloadCache) })",
        1,
    )
    return out


patch(NAV, patch_nav, "manga-nav")


# ---------- Koin ----------
def patch_koin(src):
    out = src
    for line in (
        "import io.legado.app.feature.manga.translation.MangaTranslationViewModel\n",
        "    viewModelOf(::MangaTranslationViewModel)\n",
    ):
        out = out.replace(line, "")
    return out


patch(KOIN, patch_koin, "manga-koin")


# ---------- 删除文件 ----------
DEL = [
    "MangaCloudOcrControls.kt",
    "MangaGlossarySheet.kt",
    "MangaInpaintModelControls.kt",
    "MangaLocalCapabilities.kt",
    "MangaModelSection.kt",
    "MangaOcrOptionsControls.kt",
    "MangaOptionItems.kt",
    "MangaTranslationContract.kt",
    "MangaTranslationDiagnosticsSheet.kt",
    "MangaTranslationGlobalSettingsContent.kt",
    "MangaTranslationOptions.kt",
    "MangaTranslationSheet.kt",
    "MangaTranslationStatus.kt",
    "MangaTranslationViewModel.kt",
]
for name in DEL:
    rel = BASE + "feature/manga/translation/" + name
    if not (ROOT / rel).exists():
        print(f"PRUNE_SAME rm-manga: {name}")
        continue
    subprocess.run(["git", "rm", "-q", rel], check=True)
    print(f"PRUNE_RM rm-manga: {name}")
    removed.append(rel)

print(f"PRUNE_SUMMARY 改动 {len(changed)} 处，删除 {len(removed)} 文件，warnings={warnings}")
if not changed and not removed:
    print("PRUNE_NOOP 没有需要改动的文件")
    raise SystemExit(0)

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    ["git", "config", "user.email",
     "41898282+github-actions[bot]@users.noreply.github.com"],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(
    ["git", "commit", "-m", "prune(batch6): 移除漫画 AI 翻译（保留数据层）"],
    check=True,
)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 6 已提交")
