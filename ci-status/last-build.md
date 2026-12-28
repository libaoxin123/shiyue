run: 52326273357
result: failure
time: 2026-12-28T15:34:29Z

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
/tmp/prune.log-CONFLICT (content): Merge conflict in app/src/main/java/io/legado/app/ui/widget/components/card/SettingCard.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/menuItem/RoundDropdownMenu.kt
--
/tmp/build.log:e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:184:30 Cannot infer type for type parameter 'R'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:185:21 None of the following candidates is applicable:
/tmp/build.log-
/tmp/build.log-fun AppText(text: String, modifier: Modifier = ..., color: Color = ..., fontSize: TextUnit = ..., fontStyle: FontStyle? = ..., fontWeight: FontWeight? = ..., fontFamily: FontFamily? = ..., letterSpacing: TextUnit = ..., textDecoration: TextDecoration? = ..., textAlign: TextAlign? = ..., lineHeight: TextUnit = ..., overflow: TextOverflow = ..., softWrap: Boolean = ..., maxLines: Int = ..., minLines: Int = ..., onTextLayout: ((TextLayoutResult) -> Unit)? = ..., style: TextStyle? = ...): Unit
/tmp/build.log-fun AppText(text: AnnotatedString, modifier: Modifier = ..., color: Color = ..., fontSize: TextUnit = ..., fontStyle: FontStyle? = ..., fontWeight: FontWeight? = ..., fontFamily: FontFamily? = ..., letterSpacing: TextUnit = ..., textDecoration: TextDecoration? = ..., textAlign: TextAlign? = ..., lineHeight: TextUnit = ..., overflow: TextOverflow = ..., softWrap: Boolean = ..., maxLines: Int = ..., minLines: Int = ..., onTextLayout: ((TextLayoutResult) -> Unit)? = ..., style: TextStyle? = ...): Unit:
/tmp/build.log-  Argument type mismatch: actual type is 'String', but 'AnnotatedString' was expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:188:38 Argument type mismatch: actual type is 'Color', but 'FontFamily?' was expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:229:9 None of the following candidates is applicable:
/tmp/build.log-
/tmp/build.log-fun AppText(text: String, modifier: Modifier = ..., color: Color = ..., fontSize: TextUnit = ..., fontStyle: FontStyle? = ..., fontWeight: FontWeight? = ..., fontFamily: FontFamily? = ..., letterSpacing: TextUnit = ..., textDecoration: TextDecoration? = ..., textAlign: TextAlign? = ..., lineHeight: TextUnit = ..., overflow: TextOverflow = ..., softWrap: Boolean = ..., maxLines: Int = ..., minLines: Int = ..., onTextLayout: ((TextLayoutResult) -> Unit)? = ..., style: TextStyle? = ...): Unit
/tmp/build.log-fun AppText(text: AnnotatedString, modifier: Modifier = ..., color: Color = ..., fontSize: TextUnit = ..., fontStyle: FontStyle? = ..., fontWeight: FontWeight? = ..., fontFamily: FontFamily? = ..., letterSpacing: TextUnit = ..., textDecoration: TextDecoration? = ..., textAlign: TextAlign? = ..., lineHeight: TextUnit = ..., overflow: TextOverflow = ..., softWrap: Boolean = ..., maxLines: Int = ..., minLines: Int = ..., onTextLayout: ((TextLayoutResult) -> Unit)? = ..., style: TextStyle? = ...): Unit:
/tmp/build.log-  Argument type mismatch: actual type is 'String', but 'AnnotatedString' was expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:232:26 Argument type mismatch: actual type is 'Color', but 'FontFamily?' was expected.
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
 * [new tag]         v0.1.39    -> v0.1.39
 * [new tag]         v0.1.40    -> v0.1.40
 * [new tag]         v0.1.42    -> v0.1.42
 * [new tag]         v0.1.43    -> v0.1.43
 * [new tag]         v0.1.44    -> v0.1.44
 * [new tag]         v0.1.45    -> v0.1.45
 * [new tag]         v0.1.48    -> v0.1.48
 * [new tag]         v0.1.49    -> v0.1.49
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   7af59a1..7d28efd  main -> main
PRUNE_9J_REPAIR: 7 个文件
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
   > Kotlin compiler: CANNOT_INFER_PARAMETER_TYPE
       Kotlin compiler error
         Cannot infer type for type parameter 'R'. Specify it explicitly.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/settingItem/SettingItem.kt:184

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 2m 16s
164 actionable tasks: 90 executed, 74 from cache
::endgroup::
```
