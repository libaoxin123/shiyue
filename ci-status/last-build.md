run: 52516134449
result: success
release-step: success
time: 2026-12-29T12:23:13Z

## apk sizes
```
21327803	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
21787982	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
28360538	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
82631912	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
83092093	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
89664618	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
PRUNE_12_REPAIR: 无残句，跳过
=== prune-batch12-repair2.py ===
[main e721d35] prune(batch12-repair2): 修掉两处残留引擎引用
 2 files changed, 2 insertions(+), 12 deletions(-)
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   58a30c3..e721d35  main -> main
PRUNE_12_R2: SettingItem 去掉 mochiListDivider 分支
PRUNE_12_R2: TinySettingItems 去掉 mochiPressDeform 分支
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
