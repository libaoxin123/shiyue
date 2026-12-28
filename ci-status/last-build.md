run: 52313395370
result: success
time: 2026-12-28T14:26:21Z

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
/tmp/prune.log-[main e29a6e1] Revert "prune(batch9h): 重做全仓 when 收敛（保留 Compose 委托 import）"
/tmp/prune.log- Date: Mon Dec 28 14:17:57 2026 +0000
/tmp/prune.log- 36 files changed, 2982 insertions(+), 951 deletions(-)
/tmp/prune.log-[main 098a6c9] prune(batch9h): 重做全仓 when 收敛（保留 Compose 委托 import）
/tmp/prune.log- 36 files changed, 951 insertions(+), 2982 deletions(-)
/tmp/prune.log-From https://github.com/libaoxin123/shiyue
/tmp/prune.log- * [new branch]      dependabot/github_actions/actions/checkout-7 -> origin/dependabot/github_actions/actions/checkout-7
/tmp/prune.log- * [new branch]      dependabot/github_actions/actions/upload-artifact-7 -> origin/dependabot/github_actions/actions/upload-artifact-7
/tmp/prune.log- * [new branch]      dependabot/gradle/androidx.annotation-annotation-1.11.0 -> origin/dependabot/gradle/androidx.annotation-annotation-1.11.0
/tmp/prune.log- * [new branch]      dependabot/gradle/androidx.biometric-biometric-1.4.0 -> origin/dependabot/gradle/androidx.biometric-biometric-1.4.0
/tmp/prune.log- * [new branch]      dependabot/gradle/androidx.collection-collection-1.7.0 -> origin/dependabot/gradle/androidx.collection-collection-1.7.0
/tmp/prune.log- * [new branch]      dependabot/gradle/androidx.core-core-ktx-1.20.0 -> origin/dependabot/gradle/androidx.core-core-ktx-1.20.0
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
PRUNE_9G unwrap: 单分支 when 1 处
PRUNE_REPAIR import: ui/widget/components/tabRow/AppTabRowIconButton.kt 清掉 10 条引擎 import
PRUNE_9G unwrap: 单分支 when 1 处
PRUNE_REPAIR import: ui/widget/components/title/SmallTitle.kt 清掉 3 条引擎 import
PRUNE_REPAIR: 重新应用 36 个文件
=== prune-batch9h-repair2.py ===
[main 1bf7fe6] fix(batch9h): 清理 when 合并后的重复局部声明
 1 file changed, 1 deletion(-)
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   098a6c9..1bf7fe6  main -> main
PRUNE_REPAIR2: app/src/main/java/io/legado/app/ui/widget/components/menuItem/RoundDropdownMenu.kt 删除重复声明 popupContainerColor（第 262 行，保留第 264 行）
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
gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_3-1798467620035.json

[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD SUCCESSFUL in 5m 46s
171 actionable tasks: 95 executed, 76 from cache
::endgroup::
```
