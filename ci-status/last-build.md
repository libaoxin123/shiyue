run: 52541750738
result: failure
release-step: failure
time: 2026-12-29T14:41:54Z

## apk sizes
```
```
## failing kotlin files
```
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt:117:8 Unresolved reference 'oxygenx'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt:119:16 Unresolved reference 'oxygenx'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt:120:39 @Composable invocations can only happen from the context of a @Composable function
```
## release error
```
* What went wrong:
Execution failed for task ':app:compileAppCoreReleaseKotlin' (registered by plugin 'com.android.internal.application').
> A failure occurred while executing org.jetbrains.kotlin.compilerRunner.btapi.BuildToolsApiCompilationWork
   > Kotlin compiler: UNRESOLVED_REFERENCE
       Kotlin compiler error
         Unresolved reference 'oxygenx'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt:117

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 4m 23s
281 actionable tasks: 243 executed, 38 from cache
::endgroup::
```
## debug error
```
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt:117:8 Unresolved reference 'oxygenx'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt:119:16 Unresolved reference 'oxygenx'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt:120:39 @Composable invocations can only happen from the context of a @Composable function
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt:122:39 @Composable invocations can only happen from the context of a @Composable function
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt:129:16 Unresolved reference 'oxygenx'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt:131:12 Unresolved reference 'oxygenx'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/topbar/MiuixScrollBehavior.kt:18:25 Unresolved reference 'oxygenx'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/topbar/MiuixScrollBehavior.kt:21:29 Unresolved reference 'nestedScrollConnection'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/topbar/MiuixScrollBehavior.kt:23:29 Unresolved reference 'collapsedFraction'.

> Task :app:compileAppCoreDebugKotlin FAILED
> Task :app:copyRoomSchemas NO-SOURCE
gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_4-1798554967503.json

[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html

FAILURE: Build failed with an exception.

* What went wrong:
Execution failed for task ':app:compileAppCoreDebugKotlin' (registered by plugin 'com.android.internal.application').
> A failure occurred while executing org.jetbrains.kotlin.compilerRunner.btapi.BuildToolsApiCompilationWork
   > Kotlin compiler: UNRESOLVED_REFERENCE
       Kotlin compiler error
         Unresolved reference 'oxygenx'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/IconSwitch.kt:117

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
 delete mode 100644 vendor/oxygenx/OxygenX-0.0.2-local.10-maven.zip
 delete mode 100644 vendor/oxygenx/README.md
 delete mode 100644 vendor/oxygenx/manifest.json
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   f8fcfc5..90e381a  main -> main
PRUNE_14: 删除 gradle/oxygenx-repository.gradle
PRUNE_14: 删除 app/mochi-compat.gradle
PRUNE_14: 删除目录 vendor/oxygenx
PRUNE_14: 删除目录 modules/coui
PRUNE_14: 删除目录 modules/mochi
PRUNE_14: 构建层残留 无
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
