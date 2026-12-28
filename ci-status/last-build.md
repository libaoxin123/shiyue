run: 52306270002
result: success
time: 2026-12-28T13:47:08Z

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
/tmp/prune.log-[main 586cfff] prune(batch9g): 控件 when(composeEngine) 只留 Material 分支
/tmp/prune.log- 3 files changed, 44 insertions(+), 240 deletions(-)
/tmp/prune.log-From https://github.com/libaoxin123/shiyue
/tmp/prune.log- * [new branch]      dependabot/github_actions/actions/checkout-7 -> origin/dependabot/github_actions/actions/checkout-7
/tmp/prune.log- * [new branch]      dependabot/github_actions/actions/upload-artifact-7 -> origin/dependabot/github_actions/actions/upload-artifact-7
/tmp/prune.log- * [new branch]      dependabot/gradle/androidx.annotation-annotation-1.11.0 -> origin/dependabot/gradle/androidx.annotation-annotation-1.11.0
/tmp/prune.log- * [new branch]      dependabot/gradle/androidx.biometric-biometric-1.4.0 -> origin/dependabot/gradle/androidx.biometric-biometric-1.4.0
/tmp/prune.log- * [new branch]      dependabot/gradle/androidx.collection-collection-1.7.0 -> origin/dependabot/gradle/androidx.collection-collection-1.7.0
/tmp/prune.log- * [new branch]      dependabot/gradle/androidx.core-core-ktx-1.20.0 -> origin/dependabot/gradle/androidx.core-core-ktx-1.20.0
/tmp/prune.log- * [new branch]      dependabot/gradle/androidx.palette-palette-1.1.0 -> origin/dependabot/gradle/androidx.palette-palette-1.1.0
/tmp/prune.log- * [new branch]      dependabot/gradle/androidx.test.uiautomator-uiautomator-2.4.1 -> origin/dependabot/gradle/androidx.test.uiautomator-uiautomator-2.4.1
/tmp/prune.log- * [new branch]      dependabot/gradle/coilCompose-3.7.0 -> origin/dependabot/gradle/coilCompose-3.7.0
/tmp/prune.log- * [new branch]      dependabot/gradle/com.github.jenly1314-zxing-lite-3.5.0 -> origin/dependabot/gradle/com.github.jenly1314-zxing-lite-3.5.0
/tmp/prune.log- * [new branch]      dependabot/gradle/com.google.gms.google-services-4.6.0 -> origin/dependabot/gradle/com.google.gms.google-services-4.6.0
/tmp/prune.log- * [new branch]      dependabot/gradle/composeTrain-1.14.0-alpha03 -> origin/dependabot/gradle/composeTrain-1.14.0-alpha03
/tmp/prune.log- * [new branch]      dependabot/gradle/glide-5.0.10 -> origin/dependabot/gradle/glide-5.0.10
/tmp/prune.log- * [new branch]      dependabot/gradle/haze-2.3.0 -> origin/dependabot/gradle/haze-2.3.0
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
 * [new tag]         v0.1.43    -> v0.1.43
 * [new tag]         v0.1.44    -> v0.1.44
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   3b9d151..586cfff  main -> main
PRUNE_9G unwrap: 单分支 when 2 处
PRUNE_9G import: ui/widget/components/IconSwitch.kt 清掉 4 条无用 import
PRUNE_9G unwrap: 单分支 when 2 处
PRUNE_9G import: ui/widget/components/checkBox/AppCheckbox.kt 清掉 10 条无用 import
PRUNE_9G unwrap: 单分支 when 2 处
PRUNE_9G import: ui/widget/components/button/AppButton.kt 清掉 7 条无用 import
PRUNE_9G: ui/widget/components/IconSwitch.kt(2段/2变量), ui/widget/components/checkBox/AppCheckbox.kt(2段), ui/widget/components/button/AppButton.kt(2段)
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
gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_3-1798465163758.json

[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD SUCCESSFUL in 7m 36s
171 actionable tasks: 96 executed, 75 from cache
::endgroup::
```
