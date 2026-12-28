run: 52236340579
result: success
time: 2026-12-28T06:07:43Z

## error excerpt
```
```
## tail
```
> Task :app:mergeAppCoreDebugJniLibFolders
> Task :app:mergeAppCoreDebugNativeLibs
> Task :app:validateSigningAppCoreDebug
> Task :app:writeAppCoreDebugAppMetadata
> Task :app:writeAppCoreDebugSigningConfigVersions

> Task :app:stripAppCoreDebugDebugSymbols
Unable to strip the following libraries, packaging them as they are: libandroidx.graphics.path.so, libarchive-jni.so, libdatastore_shared_counter.so, libimage_processing_util_jni.so, libsurface_util_jni.so. Run with --info option to learn more.

> Task :app:packageAppCoreDebug
> Task :app:createAppCoreDebugApkListingFileRedirect
> Task :app:assembleAppCoreDebug
gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_4-1798438000799.json

[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD SUCCESSFUL in 54s
171 actionable tasks: 90 executed, 81 from cache
::endgroup::
```
