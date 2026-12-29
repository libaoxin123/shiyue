run: 52474195677
result: failure
time: 2026-12-29T07:41:47Z

## error excerpt
```
/tmp/prune.log:Traceback (most recent call last):
/tmp/prune.log-  File "/home/runner/work/shiyue/shiyue/scripts/prune-batch9d.py", line 172, in <module>
/tmp/prune.log-    subprocess.run(["git", "commit", "-m", "prune(batch9d): 顶栏族收敛为单一 Material 实现"], check=True)
/tmp/prune.log-    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/prune.log-  File "/usr/lib/python3.14/subprocess.py", line 578, in run
/tmp/prune.log-    raise CalledProcessError(retcode, process.args,
/tmp/prune.log-                             output=stdout, stderr=stderr)
/tmp/prune.log-subprocess.CalledProcessError: Command '['git', 'commit', '-m', 'prune(batch9d): 顶栏族收敛为单一 Material 实现']' returned non-zero exit status 1.
/tmp/prune.log-PRUNE_INFO prune-batch9d.py: 无新改动（幂等重跑），继续
/tmp/prune.log-=== prune-batch9e.py ===
/tmp/prune.log-PRUNE_SAME app-icons: 已是 Material 单实现
/tmp/prune.log-PRUNE_SAME adaptive-padding: 已无引擎分支
/tmp/prune.log-PRUNE_SUMMARY 改动 0 处，warnings=[]
/tmp/prune.log-=== prune-batch9g.py ===
/tmp/prune.log-PRUNE_SAME 9g: ui/widget/components/IconSwitch.kt
/tmp/prune.log-PRUNE_SAME 9g: ui/widget/components/checkBox/AppCheckbox.kt
/tmp/prune.log-PRUNE_SAME 9g: ui/widget/components/button/AppButton.kt
/tmp/prune.log-PRUNE_SAME 9g: 控件 when 已收敛
/tmp/prune.log-=== prune-batch9h-repair.py ===
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/AppFloatingActionButton.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt
/tmp/prune.log-CONFLICT (content): Merge conflict in app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/AppTextField.kt
/tmp/prune.log-CONFLICT (content): Merge conflict in app/src/main/java/io/legado/app/ui/widget/components/AppTextField.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/SelectionBottomBar.kt
/tmp/prune.log-CONFLICT (content): Merge conflict in app/src/main/java/io/legado/app/ui/widget/components/SelectionBottomBar.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/SplicedColumnGroup.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/card/SelectionItemCard.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/card/SettingCard.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/menu/AppActionMenu.kt
/tmp/prune.log-CONFLICT (content): Merge conflict in app/src/main/java/io/legado/app/ui/widget/components/menu/AppActionMenu.kt
--
/tmp/build.log:e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/mochi/MochiPopover.kt:27:31 Unresolved reference 'rememberMochiOverlayBackdrop'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/mochi/MochiPopover.kt:50:20 Unresolved reference 'rememberMochiOverlayBackdrop'.
/tmp/build.log-
/tmp/build.log-> Task :app:compileAppCoreDebugKotlin FAILED
/tmp/build.log-> Task :app:copyRoomSchemas NO-SOURCE
/tmp/build.log-gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_3-1798529977742.json
/tmp/build.log-
/tmp/build.log-[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html
/tmp/build.log-
/tmp/build.log-FAILURE: Build failed with an exception.
/tmp/build.log-
/tmp/build.log-* What went wrong:
/tmp/build.log-Execution failed for task ':app:compileAppCoreDebugKotlin' (registered by plugin 'com.android.internal.application').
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
 * [new tag]         v0.1.63    -> v0.1.63
 * [new tag]         v0.1.64    -> v0.1.64
 * [new tag]         v0.1.65    -> v0.1.65
 * [new tag]         v0.1.66    -> v0.1.66
 * [new tag]         v0.1.67    -> v0.1.67
 * [new tag]         v0.1.68    -> v0.1.68
 * [new tag]         v0.1.69    -> v0.1.69
 * [new tag]         v0.1.70    -> v0.1.70
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   43cffef..da5b8ab  main -> main
PRUNE_9L6B: TopBarOverflowMenu 98 -> 55 行, 删 MiuixNativeTopBar.kt/AppCouiTopBar.kt/MochiBackdropRegistry.kt/MochiScrollBlurLocal.kt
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
   > Kotlin compiler: UNRESOLVED_IMPORT
       Kotlin compiler error
         Unresolved reference 'rememberMochiOverlayBackdrop'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/mochi/MochiPopover.kt:27

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 2m 12s
164 actionable tasks: 90 executed, 74 from cache
::endgroup::
```
