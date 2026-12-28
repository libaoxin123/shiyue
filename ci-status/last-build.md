run: 52336193361
result: failure
time: 2026-12-28T16:28:52Z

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
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/SelectionBottomBar.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/SplicedColumnGroup.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/card/SelectionItemCard.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/card/SettingCard.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/menuItem/RoundDropdownMenu.kt
/tmp/prune.log-CONFLICT (content): Merge conflict in app/src/main/java/io/legado/app/ui/widget/components/menuItem/RoundDropdownMenu.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/modalBottomSheet/AppModalBottomSheet.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/navigation/AppNavigationBar.kt
--
/tmp/build.log:e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt:51:48 Unresolved reference 'LocalCouiPageBackdrop'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt:241:46 Unresolved reference 'LocalCouiPageBackdrop'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt:242:25 @Composable invocations can only happen from the context of a @Composable function
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt:292:46 Unresolved reference 'LocalCouiPageBackdrop'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt:293:25 @Composable invocations can only happen from the context of a @Composable function
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/SelectionBottomBar.kt:50:48 Unresolved reference 'LocalCouiPageBackdrop'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/SelectionBottomBar.kt:116:24 Unresolved reference 'LocalCouiPageBackdrop'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/SelectionBottomBar.kt:120:28 Argument type mismatch: actual type is 'Any', but 'CouiBackdrop' was expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/ValueStepper.kt:25:49 Unresolved reference 'keyboardClick'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/ValueStepper.kt:100:18 Unresolved reference 'keyboardClick'.
/tmp/build.log-
/tmp/build.log-> Task :app:compileAppCoreDebugKotlin FAILED
/tmp/build.log-> Task :app:copyRoomSchemas NO-SOURCE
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
hint: run "git revert --abort".
hint: Disable this message with "git config set advice.mergeConflict false"
PRUNE_WARN repair: 回滚冲突，跳过
PRUNE_SAME repair: 9h 内容已收敛
=== prune-batch9h-repair2.py ===
PRUNE_SAME repair2: 无重复局部声明
=== prune-batch9i.py ===
PRUNE_SAME 9i: 无引擎等值比较可折叠
=== prune-batch9k.py ===
PRUNE_SAME 9k: 已是 Material 单实现
=== prune-batch9l1.py ===
PRUNE_SAME 9l1: 引擎专属零引用文件已删除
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
         Unresolved reference 'LocalCouiPageBackdrop'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt:51

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 1m 45s
164 actionable tasks: 89 executed, 75 from cache
::endgroup::
```
