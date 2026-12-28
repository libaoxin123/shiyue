run: 52230693695
result: failure
time: 2026-12-28T05:25:45Z

## error excerpt
```
FAILURE: Build failed with an exception.

* What went wrong:
Execution failed for task ':app:compileAppCoreDebugKotlin' (registered by plugin 'com.android.internal.application').
> A failure occurred while executing org.jetbrains.kotlin.compilerRunner.btapi.BuildToolsApiCompilationWork
   > Kotlin compiler: VALUE_PARAMETER_WITHOUT_EXPLICIT_TYPE
       Kotlin compiler error
         An explicit type is required on a value parameter.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/config/readConfig/ReadConfigScreen.kt:73

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 2m 44s
164 actionable tasks: 89 executed, 75 from cache
::endgroup::
```
## tail
```
FAILURE: Build failed with an exception.

* What went wrong:
Execution failed for task ':app:compileAppCoreDebugKotlin' (registered by plugin 'com.android.internal.application').
> A failure occurred while executing org.jetbrains.kotlin.compilerRunner.btapi.BuildToolsApiCompilationWork
   > Kotlin compiler: VALUE_PARAMETER_WITHOUT_EXPLICIT_TYPE
       Kotlin compiler error
         An explicit type is required on a value parameter.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/config/readConfig/ReadConfigScreen.kt:73

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 2m 44s
164 actionable tasks: 89 executed, 75 from cache
::endgroup::
```
