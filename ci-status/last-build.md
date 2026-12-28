run: 52215043320
result: success
time: 2026-12-28T03:22:01Z

## error excerpt
```
```
## tail
```
w: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/web/KtorServer.kt:46:21 'fun setLenient(): GsonBuilder!' is deprecated. Deprecated in Java.
w: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/web/KtorServer.kt:91:34 'val dispose: () -> Unit' is deprecated. Use release instead.

> Task :app:compileAppCoreDebugJavaWithJavac
> Task :app:copyRoomSchemas NO-SOURCE
> Task :app:compressAppCoreDebugJavaRes FROM-CACHE
> Task :app:mergeAppCoreDebugJavaResource
> Task :app:dexBuilderAppCoreDebug
> Task :app:mergeProjectDexAppCoreDebug
> Task :app:packageAppCoreDebug
> Task :app:createAppCoreDebugApkListingFileRedirect
> Task :app:assembleAppCoreDebug
gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_2-1798427711200.json

[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD SUCCESSFUL in 6m 41s
171 actionable tasks: 107 executed, 64 from cache
::endgroup::
```
