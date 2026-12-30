run: 52652015272
result: success
release-step: success
time: 2026-12-30T01:32:51Z

## apk sizes
```
18205281	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
18665466	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
25237929	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
71880421	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
72340602	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
78913101	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
PRUNE_16: 图标动效已存在，跳过
=== prune-batch17-icon.py ===
PRUNE_SAME 17: 图标资源已是朱印拾字，无需改动
=== prune-batch18-locale.py ===
[main 73602d4] fix(i18n): 保留 values-zh-rCN，恢复中文界面
 1 file changed, 1 insertion(+), 1 deletion(-)
From https://github.com/libaoxin123/shiyue
 * branch            main       -> FETCH_HEAD
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   8088d26..73602d4  HEAD -> main
PRUNE_18: 语言过滤改为 listOf("zh", "zh-rCN")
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
