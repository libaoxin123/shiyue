run: 52319546102
result: success
time: 2026-12-28T15:02:50Z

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
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/menuItem/RoundDropdownMenu.kt
/tmp/prune.log-CONFLICT (content): Merge conflict in app/src/main/java/io/legado/app/ui/widget/components/menuItem/RoundDropdownMenu.kt
/tmp/prune.log-error: could not revert 098a6c9... prune(batch9h): 重做全仓 when 收敛（保留 Compose 委托 import）
/tmp/prune.log-hint: After resolving the conflicts, mark them with
/tmp/prune.log-hint: "git add/rm <pathspec>", then run
/tmp/prune.log-hint: "git revert --continue".
/tmp/prune.log-hint: You can instead skip this commit with "git revert --skip".
/tmp/prune.log-hint: To abort and get back to the state before "git revert",
/tmp/prune.log-hint: run "git revert --abort".
/tmp/prune.log-hint: Disable this message with "git config set advice.mergeConflict false"
/tmp/prune.log-PRUNE_WARN repair: 回滚冲突，跳过
/tmp/prune.log-PRUNE_SAME repair: 9h 内容已收敛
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
  - app/src/main/java/io/legado/app/ui/main/bookshelf/BookshelfScreen.kt(1处/1import)
  - app/src/main/java/io/legado/app/ui/theme/AppTheme.kt(2处/2import)
  - app/src/main/java/io/legado/app/ui/theme/MiuixBarEffects.kt(1处)
  - app/src/main/java/io/legado/app/ui/theme/ThemeResolver.kt(1处)
  - app/src/main/java/io/legado/app/ui/theme/hazeStyle/HazeLegado.kt(4处/2import)
  - app/src/main/java/io/legado/app/ui/config/themeConfig/ThemeConfigScreen.kt(3处)
  - app/src/main/java/io/legado/app/ui/book/read/ReadBookRouteScreen.kt(1处/1import)
  - app/src/main/java/io/legado/app/ui/book/read/ReaderSelectionMenuSurface.kt(1处/1import)
  - app/src/main/java/io/legado/app/ui/book/read/sheet/ReaderMoreActionsSheet.kt(1处/1import)
  - app/src/main/java/io/legado/app/ui/book/manage/BookshelfManageScreen.kt(1处/2import)
  - app/src/main/java/io/legado/app/ui/book/readaloud/ReadAloudBarCapsule.kt(5处)
  - app/src/main/java/io/legado/app/ui/book/info/BookInfoScreen.kt(3处/1import)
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
> Task :app:compressAppCoreDebugJavaRes FROM-CACHE
> Task :app:mergeAppCoreDebugJavaResource
> Task :app:dexBuilderAppCoreDebug
> Task :app:mergeProjectDexAppCoreDebug
> Task :app:packageAppCoreDebug
> Task :app:createAppCoreDebugApkListingFileRedirect
> Task :app:assembleAppCoreDebug
gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_3-1798469733246.json

[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD SUCCESSFUL in 6m 58s
171 actionable tasks: 95 executed, 76 from cache
::endgroup::
```
