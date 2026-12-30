run: 52679077897
result: success
release-step: success
time: 2026-12-30T04:54:13Z

## apk sizes
```
18205705	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
18665884	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
25238345	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
71897239	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
72357413	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
78929917	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
=== prune-batch21-reader-perf.py ===
[main 932d41a] perf(reader): 折页阴影画笔缓存 + 正文图片映射 remember + 面板最长帧（批次 21）
 3 files changed, 80 insertions(+), 27 deletions(-)
 create mode 100644 app/src/main/java/io/legado/app/feature/reader/ReaderCurlShadowBrushes.kt
From https://github.com/libaoxin123/shiyue
 * branch            main       -> FETCH_HEAD
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   3daa256..932d41a  HEAD -> main
PRUNE_21: 写入 app/src/main/java/io/legado/app/feature/reader/ReaderCurlShadowBrushes.kt
PRUNE_21: 写入 app/src/main/java/io/legado/app/feature/reader/ReaderCanvasSurface.kt
PRUNE_21: 写入 app/src/main/java/io/legado/app/ui/perf/PerfOverlay.kt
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
