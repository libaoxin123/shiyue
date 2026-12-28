run: 52251750089
result: failure
time: 2026-12-28T07:59:24Z

## error excerpt
```
/tmp/prune.log:PRUNE_WARN info-knowledge: 在 app/src/main/java/io/legado/app/ui/book/info/BookInfoScreen.kt 找不到锚点（跳过，由编译报错暴露）
/tmp/prune.log-PRUNE_SAME edit-knowledge: app/src/main/java/io/legado/app/ui/book/info/edit/BookInfoEditScreen.kt 已是目标状态
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookCharacterDetailScreen.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookCharacterDetailViewModel.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookCharacterListContract.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookCharacterListScreen.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookCharacterListViewModel.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookCharacterNetworkScreen.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookCharacterNetworkViewModel.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookEventDetailScreen.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookEventDetailViewModel.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookEventListContract.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookEventListScreen.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookEventListViewModel.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookKnowledgeContract.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookKnowledgeDetailScreen.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookKnowledgeDetailViewModel.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookKnowledgeListContract.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookKnowledgeListScreen.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: BookKnowledgeListViewModel.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-knowledge: KnowledgeSharedComponents.kt 已不存在
/tmp/prune.log-PRUNE_SUMMARY 改动 0 处，删除 0 文件，warnings=['info-knowledge']
/tmp/prune.log-PRUNE_NOOP 没有需要改动的文件
/tmp/prune.log-PRUNE_BASELINE guard: 移除已删文件基线 io/legado/app/ui/config/CheckSourceConfig.kt
/tmp/prune.log-PRUNE_BASELINE guard: 移除已删文件基线 io/legado/app/ui/rss/article/RssArticlesCompose.kt
/tmp/prune.log-PRUNE_DONE guard-baseline: 清理 2 条
--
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
/tmp/build.log-gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_6-1798444646596.json
```
## prune log
```
PRUNE_SAME edit-knowledge: app/src/main/java/io/legado/app/ui/book/info/edit/BookInfoEditScreen.kt 已是目标状态
PRUNE_SAME rm-knowledge: BookCharacterDetailScreen.kt 已不存在
PRUNE_SAME rm-knowledge: BookCharacterDetailViewModel.kt 已不存在
PRUNE_SAME rm-knowledge: BookCharacterListContract.kt 已不存在
PRUNE_SAME rm-knowledge: BookCharacterListScreen.kt 已不存在
PRUNE_SAME rm-knowledge: BookCharacterListViewModel.kt 已不存在
PRUNE_SAME rm-knowledge: BookCharacterNetworkScreen.kt 已不存在
PRUNE_SAME rm-knowledge: BookCharacterNetworkViewModel.kt 已不存在
PRUNE_SAME rm-knowledge: BookEventDetailScreen.kt 已不存在
PRUNE_SAME rm-knowledge: BookEventDetailViewModel.kt 已不存在
PRUNE_SAME rm-knowledge: BookEventListContract.kt 已不存在
PRUNE_SAME rm-knowledge: BookEventListScreen.kt 已不存在
PRUNE_SAME rm-knowledge: BookEventListViewModel.kt 已不存在
PRUNE_SAME rm-knowledge: BookKnowledgeContract.kt 已不存在
PRUNE_SAME rm-knowledge: BookKnowledgeDetailScreen.kt 已不存在
PRUNE_SAME rm-knowledge: BookKnowledgeDetailViewModel.kt 已不存在
PRUNE_SAME rm-knowledge: BookKnowledgeListContract.kt 已不存在
PRUNE_SAME rm-knowledge: BookKnowledgeListScreen.kt 已不存在
PRUNE_SAME rm-knowledge: BookKnowledgeListViewModel.kt 已不存在
PRUNE_SAME rm-knowledge: KnowledgeSharedComponents.kt 已不存在
PRUNE_SUMMARY 改动 0 处，删除 0 文件，warnings=['info-knowledge']
PRUNE_NOOP 没有需要改动的文件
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

BUILD FAILED in 2m
164 actionable tasks: 88 executed, 76 from cache
::endgroup::
```
