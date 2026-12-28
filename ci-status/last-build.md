run: 52240216288
result: failure
time: 2026-12-28T06:38:04Z

## error excerpt
```
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/main/MainActivity.kt:99:30 Unresolved reference 'video'.
e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/main/MainActivity.kt:489:9 Unresolved reference 'enterVideoPip'.

> Task :app:compileAppCoreDebugKotlin FAILED
> Task :app:copyRoomSchemas NO-SOURCE
gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_3-1798439728143.json

[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html

FAILURE: Build failed with an exception.

* What went wrong:
Execution failed for task ':app:compileAppCoreDebugKotlin' (registered by plugin 'com.android.internal.application').
> A failure occurred while executing org.jetbrains.kotlin.compilerRunner.btapi.BuildToolsApiCompilationWork
   > Kotlin compiler: UNRESOLVED_IMPORT
       Kotlin compiler error
         Unresolved reference 'video'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/main/MainActivity.kt:99

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

```
## tail
```
FAILURE: Build failed with an exception.

* What went wrong:
Execution failed for task ':app:compileAppCoreDebugKotlin' (registered by plugin 'com.android.internal.application').
> A failure occurred while executing org.jetbrains.kotlin.compilerRunner.btapi.BuildToolsApiCompilationWork
   > Kotlin compiler: UNRESOLVED_IMPORT
       Kotlin compiler error
         Unresolved reference 'video'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/main/MainActivity.kt:99

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 2m 38s
164 actionable tasks: 89 executed, 75 from cache
::endgroup::
```
