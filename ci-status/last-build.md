run: 52530254858
result: success
release-step: success
time: 2026-12-29T13:54:30Z

## apk sizes
```
21310847	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
21771024	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
28343586	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
82599148	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
83059325	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
89631862	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
PRUNE_WARN 13: ui/config/themeConfig/ThemeConfigContract.kt 未找到待删行：data class SetUsePagerTopBar(val enabled: Boolean) : ThemeConfigIntent
PRUNE_WARN 13: ui/config/themeConfig/ThemeConfigViewModel.kt 未找到待删行：is ThemeConfigIntent.SetUsePagerTopBar -> updateAppShell {
PRUNE_WARN 13: ui/main/MainContract.kt 未找到待删行：val usePagerTopBar: Boolean = false,
PRUNE_WARN 13: ui/main/MainViewModel.kt 未找到待删行：usePagerTopBar = appShell.usePagerTopBar,
PRUNE_WARN 13: feature/settings/search/SettingsSearchCatalog.kt 未找到待删行：SettingsSearchItem("theme.use_pager_top_bar", SettingsSearchPage.Theme, R.string.use_pager_top_bar, groupIndex = 3, groupTitleRes = R.string.main_navigation_settings, descriptionRes = R.string.use_pager_top_bar_summary, parentId = "theme.compose_engine"),
PRUNE_WARN 13: feature/settings/search/SettingsSearchCatalog.kt 未找到替换点：parentId = "theme.use_pager_top_bar"
=== prune-batch13-repair.py ===
[main 12b2dce] prune(batch13-repair): 清掉残留调用与 combinedClickable 重载不匹配
 2 files changed, 2 deletions(-)
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   1f5b42e..12b2dce  main -> main
=== prune-empty-koin.py ===
PRUNE_EMPTY koin: viewModel { (bookUrl: String, characterId: String?) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String, entryId: String?) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String, eventId: String?) ->
PRUNE_DONE empty-koin: 清理 7 个空块
=== prune-guard-baseline.py ===
PRUNE_BASELINE guard: 移除已删文件基线 io/legado/app/ui/config/CheckSourceConfig.kt
PRUNE_BASELINE guard: 移除已删文件基线 io/legado/app/ui/rss/article/RssArticlesCompose.kt
PRUNE_DONE guard-baseline: 清理 2 条
```
## tail
```
no build log
```
