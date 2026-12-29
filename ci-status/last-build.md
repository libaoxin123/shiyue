run: 52501036611
result: success
release-step: success
time: 2026-12-29T10:49:33Z

## apk sizes
```
21327807	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
21787984	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
28360532	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
82648291	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
83108459	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
89681000	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
FileNotFoundError: [Errno 2] No such file or directory: 'app/src/main/java/io/legado/app/ui/theme/MiuixBarEffects.kt'
PRUNE_INFO prune-batch9l6c.py: 无新改动（幂等重跑），继续
=== prune-batch9l6d.py ===
PRUNE_SAME 9l6d: 弹层族已收敛
=== prune-batch11.py ===
[main 7e9021b] prune(batch11): 顶栏固定单行，删弹性顶栏开关
 11 files changed, 54 insertions(+), 109 deletions(-)
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   b7c72a1..7e9021b  main -> main
PRUNE_11: 顶栏 218 -> 179 行（去掉弹性分支）
PRUNE_11: 顶栏固定单行（pinned 64dp），删 useFlexibleTopAppBar 设置项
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
