run: 52525986729
result: failure
release-step: failure
time: 2026-12-29T13:10:59Z

## apk sizes
```
```
## failing kotlin files
```
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/feature/explore/ExploreMainRoute.kt:105:25 Unresolved reference 'pagerBottomBarState'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:137:22 None of the following candidates is applicable:
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/feature/explore/ExploreMainRoute.kt:105:25 Unresolved reference 'pagerBottomBarState'.
```
## release error
```
* What went wrong:
Execution failed for task ':app:compileAppCoreReleaseKotlin' (registered by plugin 'com.android.internal.application').
> A failure occurred while executing org.jetbrains.kotlin.compilerRunner.btapi.BuildToolsApiCompilationWork
   > Kotlin compiler: UNRESOLVED_REFERENCE
       Kotlin compiler error
         Unresolved reference 'pagerBottomBarState'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/feature/explore/ExploreMainRoute.kt:105

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 3m 16s
227 actionable tasks: 153 executed, 74 from cache
::endgroup::
```
## debug error
```
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/feature/explore/ExploreMainRoute.kt:105:25 Unresolved reference 'pagerBottomBarState'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:137:22 None of the following candidates is applicable:

fun Modifier.combinedClickable(enabled: Boolean = ..., onClickLabel: String? = ..., role: Role? = ..., onLongClickLabel: String? = ..., onLongClick: (() -> Unit)? = ..., onDoubleClick: (() -> Unit)? = ..., hapticFeedbackEnabled: Boolean = ..., interactionSource: MutableInteractionSource? = ..., onClick: () -> Unit): Modifier:
  No parameter with name 'indication' found.

fun Modifier.combinedClickable(interactionSource: MutableInteractionSource?, indication: Indication?, enabled: Boolean = ..., onClickLabel: String? = ..., role: Role? = ..., onLongClickLabel: String? = ..., onLongClick: (() -> Unit)? = ..., onDoubleClick: (() -> Unit)? = ..., hapticFeedbackEnabled: Boolean = ..., onClick: () -> Unit): Modifier:
  No value passed for parameter 'interactionSource'.

> Task :app:compileAppCoreDebugKotlin FAILED
> Task :app:copyRoomSchemas NO-SOURCE
gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_4-1798549670915.json

[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html

FAILURE: Build failed with an exception.

* What went wrong:
Execution failed for task ':app:compileAppCoreDebugKotlin' (registered by plugin 'com.android.internal.application').
> A failure occurred while executing org.jetbrains.kotlin.compilerRunner.btapi.BuildToolsApiCompilationWork
   > Kotlin compiler: UNRESOLVED_REFERENCE
       Kotlin compiler error
         Unresolved reference 'pagerBottomBarState'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/feature/explore/ExploreMainRoute.kt:105

* Try:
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
[main 8acd903] prune(batch13/9l6f): 拆掉横划顶栏与最后的引擎界面胶水
 2 files changed, 34 insertions(+), 32 deletions(-)
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   7e86bd9..8acd903  main -> main
=== prune-batch13c.py ===
[main f812a9b] prune(batch13c/9l6f): SettingItem 与设置项去 COUI
 13 files changed, 23 insertions(+), 87 deletions(-)
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   8acd903..f812a9b  main -> main
PRUNE_13: 残留 无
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
