run: 52513602217
result: failure
release-step: failure
time: 2026-12-29T11:54:45Z

## apk sizes
```
```
## failing kotlin files
```
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:250:21 Unresolved reference 'mochiGrouped'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/TinySettingItems.kt:130:18 Unresolved reference 'mochiPressDeform'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:250:21 Unresolved reference 'mochiGrouped'.
```
## release error
```
* What went wrong:
Execution failed for task ':app:compileAppCoreReleaseKotlin' (registered by plugin 'com.android.internal.application').
> A failure occurred while executing org.jetbrains.kotlin.compilerRunner.btapi.BuildToolsApiCompilationWork
   > Kotlin compiler: UNRESOLVED_REFERENCE
       Kotlin compiler error
         Unresolved reference 'mochiGrouped'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:250

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 3m 15s
227 actionable tasks: 153 executed, 74 from cache
::endgroup::
```
## debug error
```
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:250:21 Unresolved reference 'mochiGrouped'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/TinySettingItems.kt:130:18 Unresolved reference 'mochiPressDeform'.

> Task :app:compileAppCoreDebugKotlin FAILED
> Task :app:copyRoomSchemas NO-SOURCE
gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_4-1798545103844.json

[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html

FAILURE: Build failed with an exception.

* What went wrong:
Execution failed for task ':app:compileAppCoreDebugKotlin' (registered by plugin 'com.android.internal.application').
> A failure occurred while executing org.jetbrains.kotlin.compilerRunner.btapi.BuildToolsApiCompilationWork
   > Kotlin compiler: UNRESOLVED_REFERENCE
       Kotlin compiler error
         Unresolved reference 'mochiGrouped'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:250

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.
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
PRUNE_12: ui/widget/components/text/AppText.kt 清死分支 4 处
PRUNE_12: ui/widget/components/icon/AppIcon.kt 清死分支 1 处
PRUNE_12: ui/book/read/sheet/ReaderMoreActionsSheet.kt 清死分支 1 处
PRUNE_12: 残留 ui/widget/components/SelectionBottomBar.kt (engine import), ui/widget/components/settingItem/SettingItem.kt (engine import), ui/widget/components/text/AnimatedText.kt (engine import), ui/main/MainPagerTopBar.kt (engine import), ui/main/MainNavigationTransition.kt (engine import)
PRUNE_12: 改动 24 处；删除引擎死文件 4 个；SplicedColumnGroup / AppVerticalOverscroll 纯 M3 化
=== prune-batch12-repair.py ===
[main 71bfbc5] prune(batch12-repair): 修复 SettingCard 假分组残句
 1 file changed, 1 insertion(+), 1 deletion(-)
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   5bd432d..71bfbc5  main -> main
PRUNE_12_REPAIR: SettingCard 残句已修复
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
