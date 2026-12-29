run: 52551511926
result: success
release-step: success
time: 2026-12-29T15:39:47Z

## apk sizes
```
18024367	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
18484547	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
25057011	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
71630251	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
72090439	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
78662927	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
 delete mode 100644 app/src/main/res/values-zh-rHK/multi_pane.xml
 delete mode 100644 app/src/main/res/values-zh-rHK/strings.xml
 delete mode 100644 app/src/main/res/values-zh-rTW/arrays.xml
 delete mode 100644 app/src/main/res/values-zh-rTW/multi_pane.xml
 delete mode 100644 app/src/main/res/values-zh-rTW/strings.xml
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   755ef7b..cae97e6  main -> main
PRUNE_15: 加入 localeFilters
PRUNE_15: 删除 app/src/main/res/values-zh-rHK
PRUNE_15: 删除 app/src/main/res/values-zh-rTW
PRUNE_15: 保留语言 default + zh（简中）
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
