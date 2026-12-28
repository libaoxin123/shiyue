run: 52246753209
result: failure
time: 2026-12-28T07:22:24Z

## error excerpt
```
/tmp/build.log:FAILURE: Build failed with an exception.
/tmp/build.log-
/tmp/build.log-* What went wrong:
/tmp/build.log-Execution failed for task ':verifyConfigArchitecture' (registered in build file 'build.gradle.kts').
/tmp/build.log-> 配置架构护栏失败:
/tmp/build.log-  app/src/main/java/io/legado/app/ui/rss/article/RssArticlesCompose.kt: 文件已移除，请删除 UI DAO 直连基线
/tmp/build.log-
/tmp/build.log-* Try:
/tmp/build.log-> Run with --stacktrace option to get the stack trace.
/tmp/build.log-> Run with --info or --debug option to get more log output.
/tmp/build.log-> Run with --scan to get full insights from a Build Scan (powered by Develocity).
/tmp/build.log-> Get more help at https://help.gradle.org.
/tmp/build.log-
/tmp/build.log-Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.
/tmp/build.log-
/tmp/build.log-You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.
/tmp/build.log-
/tmp/build.log-For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.
/tmp/build.log-
/tmp/build.log-BUILD FAILED in 24s
/tmp/build.log-106 actionable tasks: 62 executed, 44 from cache
/tmp/build.log-::endgroup::
```
## prune log
```
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/article/RssSortViewModel.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/favorites/RssFavoritesScreen.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/favorites/RssFavoritesViewModel.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/read/ReadRssViewModel.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/read/RedirectPolicy.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/read/RssReadRouteScreen.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/read/RssReadWebController.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/source/debug/RssSourceDebugContract.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/source/debug/RssSourceDebugRoute.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/source/debug/RssSourceDebugScreen.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/source/debug/RssSourceDebugViewModel.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/source/edit/RssSourceEditContract.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/source/edit/RssSourceEditRoute.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/source/edit/RssSourceEditScreen.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/source/edit/RssSourceEditViewModel.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/source/manage/RssSourceScreen.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/source/manage/RssSourceViewModel.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/subscription/RuleSubScreen.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/ui/rss/subscription/RuleSubViewModel.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/feature/rss/source/RssSourceImportDialog.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/feature/rss/source/RssSourceImportViewModel.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/api/controller/RssSourceController.kt
PRUNE_RM rm-rss: app/src/main/java/io/legado/app/web/socket/RssSourceDebugWebSocket.kt
PRUNE_SUMMARY 改动 6 处，删除 28 文件，warnings=[]
PRUNE_DONE 批次 2 已提交
```
## tail
```
* What went wrong:
Execution failed for task ':verifyConfigArchitecture' (registered in build file 'build.gradle.kts').
> 配置架构护栏失败:
  app/src/main/java/io/legado/app/ui/rss/article/RssArticlesCompose.kt: 文件已移除，请删除 UI DAO 直连基线

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 24s
106 actionable tasks: 62 executed, 44 from cache
::endgroup::
```
