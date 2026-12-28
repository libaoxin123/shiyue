run: 52250304777
result: failure
time: 2026-12-28T07:49:31Z

## error excerpt
```
/tmp/build.log:e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:724:5 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:724:15 Argument type mismatch: actual type is 'Scope.(ParametersHolder) -> Unit', but 'Scope.(ParametersHolder) -> uninferred T (of fun <T : ViewModel> Module.viewModel)' was expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:726:5 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:726:15 Argument type mismatch: actual type is 'Scope.(ParametersHolder) -> Unit', but 'Scope.(ParametersHolder) -> uninferred T (of fun <T : ViewModel> Module.viewModel)' was expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:728:5 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:728:15 Argument type mismatch: actual type is 'Scope.(ParametersHolder) -> Unit', but 'Scope.(ParametersHolder) -> uninferred T (of fun <T : ViewModel> Module.viewModel)' was expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:730:5 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:730:15 Argument type mismatch: actual type is 'Scope.(ParametersHolder) -> Unit', but 'Scope.(ParametersHolder) -> uninferred T (of fun <T : ViewModel> Module.viewModel)' was expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:751:5 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:751:15 Argument type mismatch: actual type is 'Scope.(ParametersHolder) -> Unit', but 'Scope.(ParametersHolder) -> uninferred T (of fun <T : ViewModel> Module.viewModel)' was expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:753:5 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:753:15 Argument type mismatch: actual type is 'Scope.(ParametersHolder) -> Unit', but 'Scope.(ParametersHolder) -> uninferred T (of fun <T : ViewModel> Module.viewModel)' was expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:755:5 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:755:15 Argument type mismatch: actual type is 'Scope.(ParametersHolder) -> Unit', but 'Scope.(ParametersHolder) -> uninferred T (of fun <T : ViewModel> Module.viewModel)' was expected.
/tmp/build.log-
/tmp/build.log-> Task :app:compileAppCoreDebugKotlin FAILED
/tmp/build.log-> Task :app:copyRoomSchemas NO-SOURCE
/tmp/build.log-gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_6-1798444026992.json
/tmp/build.log-
/tmp/build.log-[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html
/tmp/build.log-
/tmp/build.log-FAILURE: Build failed with an exception.
/tmp/build.log-
/tmp/build.log-* What went wrong:
/tmp/build.log-Execution failed for task ':app:compileAppCoreDebugKotlin' (registered by plugin 'com.android.internal.application').
/tmp/build.log-> A failure occurred while executing org.jetbrains.kotlin.compilerRunner.btapi.BuildToolsApiCompilationWork
/tmp/build.log-   > Kotlin compiler: CANNOT_INFER_PARAMETER_TYPE
/tmp/build.log-       Kotlin compiler error
/tmp/build.log-         Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:724
/tmp/build.log-
```
## prune log
```
PRUNE_EDIT edit-knowledge: app/src/main/java/io/legado/app/ui/book/info/edit/BookInfoEditScreen.kt
PRUNE_RM rm-knowledge: BookCharacterDetailScreen.kt
PRUNE_RM rm-knowledge: BookCharacterDetailViewModel.kt
PRUNE_RM rm-knowledge: BookCharacterListContract.kt
PRUNE_RM rm-knowledge: BookCharacterListScreen.kt
PRUNE_RM rm-knowledge: BookCharacterListViewModel.kt
PRUNE_RM rm-knowledge: BookCharacterNetworkScreen.kt
PRUNE_RM rm-knowledge: BookCharacterNetworkViewModel.kt
PRUNE_RM rm-knowledge: BookEventDetailScreen.kt
PRUNE_RM rm-knowledge: BookEventDetailViewModel.kt
PRUNE_RM rm-knowledge: BookEventListContract.kt
PRUNE_RM rm-knowledge: BookEventListScreen.kt
PRUNE_RM rm-knowledge: BookEventListViewModel.kt
PRUNE_RM rm-knowledge: BookKnowledgeContract.kt
PRUNE_RM rm-knowledge: BookKnowledgeDetailScreen.kt
PRUNE_RM rm-knowledge: BookKnowledgeDetailViewModel.kt
PRUNE_RM rm-knowledge: BookKnowledgeListContract.kt
PRUNE_RM rm-knowledge: BookKnowledgeListScreen.kt
PRUNE_RM rm-knowledge: BookKnowledgeListViewModel.kt
PRUNE_RM rm-knowledge: KnowledgeSharedComponents.kt
PRUNE_SUMMARY 改动 4 处，删除 19 文件，warnings=[]
PRUNE_DONE 批次 3 已提交
PRUNE_BASELINE guard: 移除已删文件基线 io/legado/app/ui/config/CheckSourceConfig.kt
PRUNE_BASELINE guard: 移除已删文件基线 io/legado/app/ui/rss/article/RssArticlesCompose.kt
PRUNE_DONE guard-baseline: 清理 2 条
```
## tail
```
   > Kotlin compiler: CANNOT_INFER_PARAMETER_TYPE
       Kotlin compiler error
         Cannot infer type for type parameter 'T'. Specify it explicitly.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:724

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 2m 27s
164 actionable tasks: 89 executed, 75 from cache
::endgroup::
```
