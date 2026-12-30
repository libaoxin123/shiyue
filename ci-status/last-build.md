run: 52684079203
result: success
release-step: success
time: 2026-12-30T05:30:57Z

## apk sizes
```
18205726	app/build/outputs/apk/appCore/release/app-app-core-armeabi-v7a-release.apk
18665902	app/build/outputs/apk/appCore/release/app-app-core-arm64-v8a-release.apk
25238354	app/build/outputs/apk/appCore/release/app-app-core-universal-release.apk
71897259	app/build/outputs/apk/appCore/debug/app-app-core-armeabi-v7a-debug.apk
72357430	app/build/outputs/apk/appCore/debug/app-app-core-arm64-v8a-debug.apk
78929933	app/build/outputs/apk/appCore/debug/app-app-core-universal-debug.apk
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
PRUNE_21: 写入 app/src/main/java/io/legado/app/ui/perf/PerfOverlay.kt
=== prune-batch22-version.py ===
[main 477d79c] chore(version): 应用内版本号跟随发布 tag v0.1.<run>（批次 22）
 1 file changed, 5 insertions(+), 1 deletion(-)
From https://github.com/libaoxin123/shiyue
 * branch            main       -> FETCH_HEAD
   9e6b613..01e270f  main       -> origin/main
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
 ! [remote rejected] HEAD -> main (cannot lock ref 'refs/heads/main': is at 477d79c3e9713fe7aae34ce3ce2fc9b77bdb2a0e but expected 01e270f1da83655405ad9d2d4381d58348992e6b)
error: failed to push some refs to 'https://github.com/libaoxin123/shiyue'
PRUNE_22: 写入 app/build.gradle.kts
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
