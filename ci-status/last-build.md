run: 52242887821
result: success
time: 2026-12-28T07:01:34Z

## error excerpt
```
/tmp/prune.log:PRUNE_SAME nav-video-stub: app/src/main/java/io/legado/app/ui/main/MainNavGraph.kt 已是目标状态
/tmp/prune.log-PRUNE_SAME koin-video: app/src/main/java/io/legado/app/di/appModule.kt 已是目标状态
/tmp/prune.log-PRUNE_EDIT main-activity-pip: app/src/main/java/io/legado/app/ui/main/MainActivity.kt
/tmp/prune.log-PRUNE_SAME default-buttons: app/src/main/java/io/legado/app/ui/book/read/ReadButtonConfigDelegate.kt 已是目标状态
/tmp/prune.log-PRUNE_SAME rm-video: app/src/main/java/io/legado/app/ui/book/video/VideoPlayerContract.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-video: app/src/main/java/io/legado/app/ui/book/video/VideoPlayerScreen.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-video: app/src/main/java/io/legado/app/ui/book/video/VideoPlayerViewModel.kt 已不存在
/tmp/prune.log-PRUNE_DONE 批次 1 已提交，warnings=[]
```
## prune log
```
[main 1c9d47e] prune(batch1): 移除视频播放与阅读菜单默认朗读按钮
 1 file changed, 2 deletions(-)
From https://github.com/libaoxin123/shiyue
 * branch            main       -> FETCH_HEAD
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   bde58cf..1c9d47e  HEAD -> main
PRUNE_SAME nav-video-stub: app/src/main/java/io/legado/app/ui/main/MainNavGraph.kt 已是目标状态
PRUNE_SAME koin-video: app/src/main/java/io/legado/app/di/appModule.kt 已是目标状态
PRUNE_EDIT main-activity-pip: app/src/main/java/io/legado/app/ui/main/MainActivity.kt
PRUNE_SAME default-buttons: app/src/main/java/io/legado/app/ui/book/read/ReadButtonConfigDelegate.kt 已是目标状态
PRUNE_SAME rm-video: app/src/main/java/io/legado/app/ui/book/video/VideoPlayerContract.kt 已不存在
PRUNE_SAME rm-video: app/src/main/java/io/legado/app/ui/book/video/VideoPlayerScreen.kt 已不存在
PRUNE_SAME rm-video: app/src/main/java/io/legado/app/ui/book/video/VideoPlayerViewModel.kt 已不存在
PRUNE_DONE 批次 1 已提交，warnings=[]
```
## tail
```
> Task :app:compressAppCoreDebugJavaRes
> Task :app:mergeAppCoreDebugJavaResource
> Task :app:dexBuilderAppCoreDebug
> Task :app:mergeProjectDexAppCoreDebug
> Task :app:packageAppCoreDebug
> Task :app:createAppCoreDebugApkListingFileRedirect
> Task :app:assembleAppCoreDebug
gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_3-1798440898443.json

[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD SUCCESSFUL in 6m 26s
171 actionable tasks: 96 executed, 75 from cache
::endgroup::
```
