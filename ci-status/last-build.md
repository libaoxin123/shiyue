run: 52637383925
result: success
release-step: success
time: 2026-12-29T23:58:10Z

## apk sizes
```
18024357	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
18484543	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
25057003	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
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
nothing to commit, working tree clean
Already up to date.
Everything up-to-date
PRUNE_15: localeFilters 已存在，跳过
PRUNE_15: 保留语言 default + zh（简中）
=== prune-batch16.py ===
[main 11675e0] prune(batch16): 底部导航 M3 Expressive 动效与标签字重
 1 file changed, 48 insertions(+), 6 deletions(-)
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   454149e..11675e0  main -> main
PRUNE_16: 底部导航加入弹性缩放与标签字重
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
