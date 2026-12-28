run: 52322605295
result: failure
time: 2026-12-28T15:16:02Z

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
/tmp/build.log:e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/book/read/ReadBookRouteScreen.kt:766:64 Unresolved reference 'recordReaderWhileSelecting'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/main/MainScreen.kt:385:21 Cannot infer type for type parameter 'E'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/main/MainScreen.kt:672:92 Unresolved reference 'backdrop' on receiver of type 'Nothing'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt:216:55 Unresolved reference 'scrollBehavior' on receiver of type 'Nothing'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt:226:127 Unresolved reference 'value' on receiver of type 'Nothing'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:172:41 Unresolved reference 'summary' on receiver of type 'Nothing'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:172:65 Function invocation 'disabled()' expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:175:17 None of the following candidates is applicable:
/tmp/build.log-
/tmp/build.log-fun Icon(painter: Painter, contentDescription: String?, modifier: Modifier = ..., tint: Color = ...): Unit:
/tmp/build.log-  Argument type mismatch: actual type is 'Any', but 'Color' was expected.
/tmp/build.log-
/tmp/build.log-fun Icon(painter: Painter, tint: ColorProducer?, contentDescription: String?, modifier: Modifier = ...): Unit:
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
  app/src/main/java/io/legado/app/ui/theme/hazeStyle/HazeLegado.kt: PRUNE_9J if: 消除常量分支 4 处
  app/src/main/java/io/legado/app/ui/config/themeConfig/ThemeConfigScreen.kt: PRUNE_9J val: 常量布尔局部替换 2 处
  app/src/main/java/io/legado/app/ui/config/themeConfig/ThemeConfigScreen.kt: PRUNE_9J if: 消除常量分支 2 处
  app/src/main/java/io/legado/app/ui/book/read/ReadBookRouteScreen.kt: PRUNE_9J if: 消除常量分支 1 处
  app/src/main/java/io/legado/app/ui/book/read/ReaderSelectionMenuSurface.kt: PRUNE_9J if: 消除常量分支 1 处
  app/src/main/java/io/legado/app/ui/book/read/sheet/ReaderMoreActionsSheet.kt: PRUNE_9J if: 消除常量分支 1 处
  app/src/main/java/io/legado/app/ui/book/manage/BookshelfManageScreen.kt: PRUNE_9J val: 常量布尔局部替换 1 处
  app/src/main/java/io/legado/app/ui/book/manage/BookshelfManageScreen.kt: PRUNE_9J if: 消除常量分支 1 处
  app/src/main/java/io/legado/app/ui/book/readaloud/ReadAloudBarCapsule.kt: PRUNE_9J if: 消除常量分支 4 处
  app/src/main/java/io/legado/app/ui/book/info/BookInfoScreen.kt: PRUNE_9J val: 常量布尔局部替换 3 处
  app/src/main/java/io/legado/app/ui/book/info/BookInfoScreen.kt: PRUNE_9J if: 消除常量分支 6 处
PRUNE_9J: 39 个文件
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
   > Kotlin compiler: UNRESOLVED_REFERENCE
       Kotlin compiler error
         Unresolved reference 'recordReaderWhileSelecting'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/book/read/ReadBookRouteScreen.kt:766

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 3m 11s
164 actionable tasks: 89 executed, 75 from cache
::endgroup::
```
