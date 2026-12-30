run: 52669364064
result: success
release-step: success
time: 2026-12-30T03:32:54Z

## apk sizes
```
18205701	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
18665881	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
25238335	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
71880857	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
72341030	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
78913526	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
 5 files changed, 99 insertions(+), 1 deletion(-)
 create mode 100644 app/src/main/java/io/legado/app/model/localBook/ShiyueFileNameParser.kt
From https://github.com/libaoxin123/shiyue
 * branch            main       -> FETCH_HEAD
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   2c25627..cb4b8fa  HEAD -> main
PRUNE_20: 写入 app/src/main/java/io/legado/app/model/localBook/ShiyueFileNameParser.kt
PRUNE_20: 写入 app/src/main/java/io/legado/app/model/localBook/LocalBook.kt
PRUNE_20: 写入 app/src/main/java/io/legado/app/ui/book/readRecord/ReadRecordOverviewScreen.kt
PRUNE_20: 写入 app/src/main/res/values-zh-rCN/strings.xml
PRUNE_20: 写入 app/src/main/res/values/strings.xml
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
