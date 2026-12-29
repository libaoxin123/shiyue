run: 52528710855
result: failure
release-step: skipped
time: 2026-12-29T13:17:04Z

## apk sizes
```
```
## failing kotlin files
```
```
## release error
```
```
## debug error
```
```
## prune warn
```
PRUNE_WARN info-knowledge: 在 app/src/main/java/io/legado/app/ui/book/info/BookInfoScreen.kt 找不到锚点（跳过，由编译报错暴露）
PRUNE_WARN nav-MainRouteSettingsAi: 找不到锚点
PRUNE_WARN nav-MainRouteSettingsAiSummary: 找不到锚点
PRUNE_WARN nav-MainRouteSettingsAiPrompt: 找不到锚点
PRUNE_WARN nav-MainRouteSettingsAiProviderEdit: 找不到锚点
```
## prune log
```
PRUNE_WARN 13: ui/main/rss/RssScreen.kt 未找到待删行：topBarOverride = rssTopBarOverride,
PRUNE_WARN 13: ui/main/MainScreen.kt 未找到替换点：val engine = LegadoTheme.composeEngine
PRUNE_WARN 13: ui/main/MainScreen.kt 未找到待删行：topBar = {
PRUNE_WARN 13: ui/main/MainScreen.kt 未找到替换点：LocalMainPageIndex provides page,
PRUNE_WARN 13: ui/main/MainScreen.kt 未找到替换点：modifier = if (mainPagerTopBarAppBarState != null) {
PRUNE_WARN 13: ui/main/MainScreen.kt 未找到替换点：if (useFloatingBottomBar || usePagerTopBar) WindowInsets(0)
PRUNE_WARN 13: ui/main/MainScreen.kt 未找到待删行：// 内容已铺到导航栏下，列表至少要让出导航栏高度。
PRUNE_WARN 13: ui/main/MainScreen.kt 未找到待删行：val mainPagerBottomBarState = remember { MainPagerBottomBarState() }
PRUNE_WARN 13: ui/main/MainScreen.kt 未找到待删行：mainPagerBottomBarState.reveal()
PRUNE_WARN 13: ui/main/MainScreen.kt 未找到替换点：pageNestedScrollConnection = bottomBarScrollConnection,
PRUNE_WARN 13: MainScreen 未找到 bottomBarScrollConnection 块
PRUNE_WARN 13: ui/main/bookshelf/BookshelfScreen.kt 未找到待删行：// 横划模式把分组页签移到页面底部；没有分组或处于多选时按需隐藏。
PRUNE_WARN 13: feature/explore/ExploreMainRoute.kt 未找到待删行：bottomBar = {
=== prune-batch13b.py ===
Traceback (most recent call last):
  File "/home/runner/work/shiyue/shiyue/scripts/prune-batch13b.py", line 176, in <module>
    sys.exit(run())
             ~~~^^
  File "/home/runner/work/shiyue/shiyue/scripts/prune-batch13b.py", line 166, in run
    do_animated_text(warn)
    ~~~~~~~~~~~~~~~~^^^^^^
  File "/home/runner/work/shiyue/shiyue/scripts/prune-batch13b.py", line 158, in do_animated_text
    start = src.index("private fun TextAnimationLevel.blurTransition(")
ValueError: substring not found
PRUNE_FAIL prune-batch13b.py: 执行失败且工作树有未提交改动
```
## tail
```
no build log
```
