run: 52661603939
result: success
release-step: success
time: 2026-12-30T02:43:25Z

## apk sizes
```
18205279	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
18665462	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
25237926	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
71880412	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
72340594	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
78913093	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
[main 10e770a] feat(perf): 内置性能面板 + 冷启动维护任务延后（批次 19）
 4 files changed, 136 insertions(+)
 create mode 100644 app/src/main/java/io/legado/app/ui/perf/PerfOverlay.kt
From https://github.com/libaoxin123/shiyue
 * branch            main       -> FETCH_HEAD
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   54cc6f6..10e770a  HEAD -> main
PRUNE_19: 写入 app/src/main/java/io/legado/app/ui/perf/PerfOverlay.kt
PRUNE_19: 写入 app/src/main/java/io/legado/app/ui/main/MainActivity.kt
PRUNE_19: 写入 app/src/main/java/io/legado/app/ui/about/AboutScreen.kt
PRUNE_19: 写入 app/src/main/java/io/legado/app/App.kt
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
