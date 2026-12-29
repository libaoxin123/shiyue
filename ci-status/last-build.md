run: 52544570739
result: success
release-step: success
time: 2026-12-29T15:04:26Z

## apk sizes
```
20938204	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
21398390	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
27970847	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
75233242	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
75693413	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
82265919	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
    ("coui", "io.github.itoseo", ("coui", "coui-material3", "coui-icons")),
    ("mochi", "io.github.feice11", ("mochi-compose", "mochi-ios")),
)
=== prune-batch14-repair.py ===
[main 1ea6e1b] prune(batch14-repair): 删掉 OxygenEInkSwitch / OxygenGlassScrollBehavior 死声明
 2 files changed, 45 deletions(-)
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   510c5eb..1ea6e1b  main -> main
PRUNE_14R: 删除 OxygenEInkSwitch
PRUNE_14R: 删除 OxygenGlassScrollBehavior
PRUNE_14R: kotlin 残留 无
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
