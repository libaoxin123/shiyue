run: 52488286312
result: success
release-step: success
time: 2026-12-29T09:34:10Z

## apk sizes
```
21328018	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
21788196	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
28360751	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
82648280	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
83108463	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
89680997	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
=== prune-batch9l6c.py ===
Traceback (most recent call last):
  File "/home/runner/work/shiyue/shiyue/scripts/prune-batch9l6c.py", line 190, in <module>
    sys.exit(main())
             ~~~~^^
  File "/home/runner/work/shiyue/shiyue/scripts/prune-batch9l6c.py", line 117, in main
    before_effects = open(EFFECTS, encoding="utf-8").read()
                     ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'app/src/main/java/io/legado/app/ui/theme/MiuixBarEffects.kt'
PRUNE_INFO prune-batch9l6c.py: 无新改动（幂等重跑），继续
=== prune-batch9l6d.py ===
PRUNE_SAME 9l6d: 弹层族已收敛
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
