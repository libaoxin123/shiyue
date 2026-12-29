#!/usr/bin/env python3
"""批次 13a（9l6f）：删横划顶栏宿主与各页面的 pagerTopBarHost 分支。"""
from prune13_common import *

# ---------------------------------------------------------------- 1) 横划顶栏机制
DELETE_FILES = [U + "/main/MainPagerTopBar.kt", U + "/main/MainPagerBottomTabBar.kt"]

NEW_PAGE_INDEX = NL.join([
    "package io.legado.app.ui.main",
    "",
    "import androidx.compose.runtime.staticCompositionLocalOf",
    "",
    "/** 当前页面在主壳 pager 中的下标。 */",
    "val LocalMainPageIndex = staticCompositionLocalOf { 0 }",
    "",
])

PAGE_FILES = [
    U + "/main/MainScreen.kt",
    U + "/main/bookshelf/BookshelfScreen.kt",
    U + "/main/home/HomeScreen.kt",
    U + "/main/my/MyScreen.kt",
    APP + "/feature/explore/ExploreMainRoute.kt",
    U + "/main/rss/RssScreen.kt",
]

DROP_LINES = {
    U + "/main/bookshelf/BookshelfScreen.kt": [
        ["import io.legado.app.ui.main.LocalMainPagerTopBarHost"],
        ["import io.legado.app.ui.main.LocalMainPagerBottomBarState"],
        ["import io.legado.app.ui.main.LocalMainPageIndex"],
        ["import io.legado.app.ui.main.MainPagerBottomTabBar"],
        ["val pagerTopBarHost = LocalMainPagerTopBarHost.current"],
        ["val pagerBottomBarState = LocalMainPagerBottomBarState.current"],
        ["val mainPageIndex = LocalMainPageIndex.current"],
        [
            "// 切换分组后重新露出底部页签，否则用户要先下拉一次才能看到导航。",
            "LaunchedEffect(pagerState.currentPage) {",
            "pagerBottomBarState?.reveal()",
            "}",
        ],
    ],
    U + "/main/home/HomeScreen.kt": [
        ["import io.legado.app.ui.main.LocalMainPagerTopBarHost"],
        ["import io.legado.app.ui.main.LocalMainPageIndex"],
        ["val pagerTopBarHost = LocalMainPagerTopBarHost.current"],
        ["val mainPageIndex = LocalMainPageIndex.current"],
    ],
    U + "/main/my/MyScreen.kt": [
        ["import io.legado.app.ui.main.LocalMainPagerTopBarHost"],
        ["import io.legado.app.ui.main.LocalMainPageIndex"],
        ["val pagerTopBarHost = LocalMainPagerTopBarHost.current"],
        ["val mainPageIndex = LocalMainPageIndex.current"],
    ],
    APP + "/feature/explore/ExploreMainRoute.kt": [
        ["import io.legado.app.ui.main.LocalMainPagerTopBarHost"],
        ["import io.legado.app.ui.main.LocalMainPagerBottomBarState"],
        ["import io.legado.app.ui.main.LocalMainPageIndex"],
        ["import io.legado.app.ui.main.MainPagerBottomTabBar"],
        ["val pagerTopBarHost = LocalMainPagerTopBarHost.current"],
        ["val pagerBottomBarState = LocalMainPagerBottomBarState.current"],
        ["val mainPageIndex = LocalMainPageIndex.current"],
    ],
    U + "/main/rss/RssScreen.kt": [
        ["import io.legado.app.ui.main.LocalMainPagerTopBarHost"],
        ["import io.legado.app.ui.main.MainPagerPageChromeEffect"],
        ["val pagerTopBarHost = LocalMainPagerTopBarHost.current"],
        ["val mainPageIndex = LocalMainPageIndex.current"],
        [
            "// 横划模式下主壳已经渲染顶栏，这里只保留一个空顶栏占位，避免出现两层顶栏。",
            "val rssTopBarOverride: (@Composable () -> Unit)? = if (pagerTopBarHost != null) {",
            "{}",
            "} else null",
        ],
        ["topBarOverride = rssTopBarOverride,"],
    ],
    U + "/main/MainScreen.kt": [],
}

MAIN_SCREEN_BLOCK = [
    "val engine = LegadoTheme.composeEngine",
    "// 横划顶栏只在 Oxygen 引擎下接管：它取 OxygenX 的配色、排版与收拢动画。",
    "val usePagerTopBar = false && mainUiState.usePagerTopBar",
    "val showMainBottomNavigation = mainUiState.showBottomView && !usePagerTopBar",
    "val pagerTopBarTitles = destinations.map { stringResource(it.labelId) }",
    ".let { labels -> remember(labels) { labels.toImmutableList() } }",
    "val mainPagerTopBarHost = remember { MainPagerTopBarHost() }",
    "val mainPagerTopBarAppBarState = rememberMainPagerTopBarAppBarState(usePagerTopBar)",
    "// 横划顶栏隐藏底栏后内容要自己延伸到导航栏后面，底部的可滚动留白由各页补。",
    "val navigationBarsBottom = WindowInsets.navigationBars",
    ".asPaddingValues()",
    ".calculateBottomPadding()",
]
MAIN_SCREEN_BLOCK_NEW = [
    "    val engine = LegadoTheme.composeEngine",
    "    val showMainBottomNavigation = mainUiState.showBottomView",
]

MAIN_SCREEN_TOP_BAR = [
    "topBar = {",
    "if (usePagerTopBar && !homeFullScreenOverlayVisible) {",
    "MainPagerTopBar(",
    "pagerState = pagerState,",
    "titles = pagerTopBarTitles,",
    "host = mainPagerTopBarHost,",
    "appBarState = mainPagerTopBarAppBarState,",
    ")",
    "}",
    "},",
]

MAIN_SCREEN_PROVIDES = [
    "LocalMainPageIndex provides page,",
    "LocalMainPagerTopBarHost provides",
    "if (usePagerTopBar) mainPagerTopBarHost else null,",
    "LocalMainPagerBottomBarState provides",
    "if (usePagerTopBar) mainPagerBottomBarState else null,",
]

MAIN_SCREEN_MODIFIER = [
    "modifier = if (mainPagerTopBarAppBarState != null) {",
    "Modifier",
    ".weight(1f)",
    ".nestedScroll(mainPagerTopBarAppBarState.nestedScrollConnection)",
    "} else {",
    "Modifier.weight(1f)",
    "},",
]

BOOKSHELF_BOTTOM_BAR = [
    "// 横划模式把分组页签移到页面底部；没有分组或处于多选时按需隐藏。",
    "if (pagerTopBarHost != null) {",
    "MainPagerBottomTabBar(",
    "visible = bookGroupStyle == 0 &&",
    "uiState.groups.isNotEmpty() &&",
    "!uiState.isEditMode &&",
    "pagerBottomBarState?.hidden != true,",
    ") {",
    "bookshelfGroupTabs()",
    "}",
    "}",
]

EXPLORE_BOTTOM_BAR = [
    "bottomBar = {",
    "// 横划模式把分类页签移到页面底部；源列表模式没有分类页签。",
    "if (pagerTopBarHost != null && state.showContent) {",
    "MainPagerBottomTabBar(",
    "visible = kinds.isNotEmpty() && pagerBottomBarState?.hidden != true,",
    ") {",
    "exploreKindTabs()",
    "}",
    "}",
    "},",
]


def do_layout(warn):
    """处理主页面里的 pagerTopBarHost 分支。"""
    for p in PAGE_FILES:
        src = read(p)
        rel = os.path.relpath(p, APP)
        # 表达式位置：modifier = if (...) { A } else { B }，须先处理才能定位语句块
        src, n2 = brace_if(
            src,
            "if (pagerTopBarHost != null) {",
            prefix="modifier = ",
            mode="else",
            warn=warn,
            tag=rel + " modifier",
        )
        # 注册顶栏槽位的语句：体内含 MainPagerPageChromeEffect
        src, n1 = brace_if(
            src,
            "if (pagerTopBarHost != null) {",
            mode="else_stmt",
            contains="MainPagerPageChromeEffect",
            warn=warn,
            tag=rel + " chrome",
        )
        # contentWindowInsets = if (...) { A } else { B }
        src, n4 = brace_if(
            src,
            "if (pagerTopBarHost != null) {",
            prefix="contentWindowInsets = ",
            mode="else",
            warn=warn,
            tag=rel + " insets",
        )
        # HomeScreen：topBar 里的 if (pagerTopBarHost == null) { ... }
        src, n3 = brace_if(
            src,
            "if (pagerTopBarHost == null) {",
            mode="then",
            warn=warn,
            tag=rel + " topbar",
        )
        src = drop(src, [["import io.legado.app.ui.main.MainPagerPageChromeEffect"]], rel, warn)
        for indent in ("                ", "            "):
            src = src.replace(
                indent + "scrollBehavior = if (pagerTopBarHost != null) null else scrollBehavior,",
                indent + "scrollBehavior = scrollBehavior,",
            )
        src = drop(src, [[
            "// 横划顶栏由 OxygenX 自己处理收拢，宿主不再把旧顶栏的收拢进度交给刷新门控。",
        ]], rel, warn)
        src = drop(src, DROP_LINES.get(p, []), rel, warn)
        src = src.replace("        bottomBar = {" + NL + "        }," + NL, "")
        write(p, src)
        print("PRUNE_13: " + rel + " 拆 host 分支 " + str(n1 + n2 + n3 + n4) + " 处")

    # MainScreen 的装配点
    p = U + "/main/MainScreen.kt"
    src = read(p)
    rel = os.path.relpath(p, APP)
    src = replace_block(src, MAIN_SCREEN_BLOCK, MAIN_SCREEN_BLOCK_NEW, rel, warn)
    src = drop(src, [MAIN_SCREEN_TOP_BAR], rel, warn)
    src = replace_block(
        src, MAIN_SCREEN_PROVIDES, ["                            LocalMainPageIndex provides page,"], rel, warn
    )
    src = replace_block(
        src, MAIN_SCREEN_MODIFIER, ["            modifier = Modifier.weight(1f),"], rel, warn
    )
    src = replace_block(
        src,
        ["if (useFloatingBottomBar || usePagerTopBar) WindowInsets(0)"],
        ["                if (useFloatingBottomBar) WindowInsets(0)"],
        rel,
        warn,
    )
    src = drop(src, [[
        "// 内容已铺到导航栏下，列表至少要让出导航栏高度。",
        "usePagerTopBar -> navigationBarsBottom",
    ]], rel, warn)
    src = drop(src, [
        ["val mainPagerBottomBarState = remember { MainPagerBottomBarState() }"],
        ["mainPagerBottomBarState.reveal()"],
    ], rel, warn)
    src = replace_block(
        src,
        ["pageNestedScrollConnection = bottomBarScrollConnection,"],
        ["                        pageNestedScrollConnection = pagerNestedScrollConnection,"],
        rel,
        warn,
    )

    # bottomBarScrollConnection 整块（只旁听纵向位移给页签用，页签已删）
    marker = "    val bottomBarScrollConnection = remember(pagerNestedScrollConnection, mainPagerBottomBarState) {"
    if marker in src:
        start = src.index(marker)
        brace = src.index("{", start)
        end = find_brace_end(src, brace)
        line_end = src.find(NL, end)
        comment = "    // 只旁听页面滚动的纵向位移，仍把事件原样交给 pager 自己的 fling 连接。" + NL
        prev = src.rfind(comment, 0, start)
        if prev != -1:
            start = prev
        src = src[:start] + src[line_end + 1:]
    else:
        warn.append("MainScreen 未找到 bottomBarScrollConnection 块")
    write(p, src)

    # 书架 / 发现页的底部页签栏
    p = U + "/main/bookshelf/BookshelfScreen.kt"
    src = read(p)
    src = drop(src, [BOOKSHELF_BOTTOM_BAR], os.path.relpath(p, APP), warn)
    write(p, src)

    p = APP + "/feature/explore/ExploreMainRoute.kt"
    src = read(p)
    src = drop(src, [EXPLORE_BOTTOM_BAR], os.path.relpath(p, APP), warn)
    write(p, src)

    write(U + "/main/MainPageIndex.kt", NEW_PAGE_INDEX)

def run():
    warn = []
    for f in DELETE_FILES:
        if os.path.exists(f):
            os.remove(f)
            print("PRUNE_13: 删除 " + os.path.relpath(f, APP))
    do_layout(warn)
    for w in warn:
        print("PRUNE_WARN 13: " + w)
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch13/9l6f): 拆掉横划顶栏与最后的引擎界面胶水"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])


if __name__ == "__main__":
    sys.exit(run())
