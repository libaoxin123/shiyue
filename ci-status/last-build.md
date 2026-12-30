run: 52646858253
result: success
release-step: success
time: 2026-12-30T00:52:54Z

## apk sizes
```
18023799	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
18483976	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
25056449	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
71629713	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
72089891	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
78662395	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
PRUNE_15: localeFilters 已存在，跳过
PRUNE_15: 保留语言 default + zh（简中）
=== prune-batch16.py ===
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
Already up to date.
Everything up-to-date
PRUNE_16: 图标动效已存在，跳过
=== prune-batch17-icon.py ===
PRUNE_SAME 17: 图标资源已是朱印拾字，无需改动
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
