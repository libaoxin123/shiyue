run: 52641316249
result: success
release-step: success
time: 2026-12-30T00:18:41Z

## apk sizes
```
18024366	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
18484553	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
25057016	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
71630249	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
72090426	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
78662922	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
PRUNE_15: 保留语言 default + zh（简中）
=== prune-batch16.py ===
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
Already up to date.
Everything up-to-date
PRUNE_16: 图标动效已存在，跳过
=== prune-batch17-icon.py ===
python3: can't open file '/home/runner/work/shiyue/shiyue/scripts/prune-batch17-icon.py': [Errno 2] No such file or directory
PRUNE_INFO prune-batch17-icon.py: 无新改动（幂等重跑），继续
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
