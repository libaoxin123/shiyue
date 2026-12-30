run: 52699270885
result: success
release-step: success
time: 2026-12-30T07:20:39Z

## apk sizes
```
18205695	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
18665884	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
25238340	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
71897249	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
72357425	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
78929929	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
=== prune-batch22-version.py ===
PRUNE_SAME 22: 版本号已跟随 GITHUB_RUN_NUMBER
=== prune-batch23-about-links.py ===
[main 254fa87] feat(about): 关于页开发人员/项目链接指向本仓库（批次 23）
 2 files changed, 4 insertions(+), 4 deletions(-)
From https://github.com/libaoxin123/shiyue
 * branch            main       -> FETCH_HEAD
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   f3a370b..254fa87  HEAD -> main
PRUNE_23: AboutScreen.kt 替换 3 处
PRUNE_23: MiuixAboutScreen.kt 替换 1 处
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
