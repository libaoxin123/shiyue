run: 52261182348
result: failure
time: 2026-12-28T09:02:17Z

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
/tmp/prune.log-PRUNE_SAME nav-MainRouteAiChat: 已是占位
/tmp/prune.log-PRUNE_SAME nav-aichat: app/src/main/java/io/legado/app/ui/main/MainNavGraph.kt 已是目标状态
/tmp/prune.log-PRUNE_SAME koin-aichat: app/src/main/java/io/legado/app/di/appModule.kt 已是目标状态
/tmp/prune.log-PRUNE_SAME contract-ai_chat: app/src/main/java/io/legado/app/ui/book/read/ReadBookContract.kt 已是目标状态
/tmp/prune.log-PRUNE_SAME defs-ai_chat: app/src/main/java/io/legado/app/ui/book/read/ReadMenuActionDefs.kt 已是目标状态
/tmp/prune.log-PRUNE_SAME more-ai_chat: app/src/main/java/io/legado/app/ui/book/read/sheet/ReaderMoreActionsSheet.kt 已是目标状态
/tmp/prune.log-PRUNE_SAME rm-ai: app/src/main/java/io/legado/app/ui/ai/AiTaskResultSheet.kt 已不存在
/tmp/prune.log-PRUNE_SAME rm-ai: app/src/main/java/io/legado/app/ui/ai/chat/AiChatScreen.kt 已不存在
--
/tmp/build.log:e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:659:5 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:660:9 Unresolved reference 'AiProviderEditViewModel'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:662:32 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:663:29 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:666:5 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:667:9 Unresolved reference 'AiModelEditViewModel'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:670:32 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:671:29 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-
/tmp/build.log-> Task :app:compileAppCoreDebugKotlin FAILED
/tmp/build.log-> Task :app:copyRoomSchemas NO-SOURCE
/tmp/build.log-gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_9-1798448393640.json
/tmp/build.log-
```
## prune log
```
PRUNE_RM rm-ai: AiModelEditContract.kt
PRUNE_RM rm-ai: AiModelEditScreen.kt
PRUNE_RM rm-ai: AiModelEditViewModel.kt
PRUNE_RM rm-ai: AiProviderEditContract.kt
PRUNE_RM rm-ai: AiProviderEditScreen.kt
PRUNE_RM rm-ai: AiProviderEditViewModel.kt
PRUNE_RM rm-ai: prompt/AiPromptConfigContract.kt
PRUNE_RM rm-ai: prompt/AiPromptConfigScreen.kt
PRUNE_RM rm-ai: prompt/AiPromptConfigViewModel.kt
PRUNE_RM rm-ai: summary/AiSummaryConfigContract.kt
PRUNE_RM rm-ai: summary/AiSummaryConfigScreen.kt
PRUNE_RM rm-ai: summary/AiSummaryConfigViewModel.kt
PRUNE_SUMMARY 改动 10 处，删除 15 文件，warnings=[]
PRUNE_DONE 批次 5 已提交
PRUNE_EMPTY koin: viewModel { (bookUrl: String, characterId: String?) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String, entryId: String?) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String, eventId: String?) ->
PRUNE_DONE empty-koin: 清理 7 个空块
PRUNE_BASELINE guard: 移除已删文件基线 io/legado/app/ui/config/CheckSourceConfig.kt
PRUNE_BASELINE guard: 移除已删文件基线 io/legado/app/ui/rss/article/RssArticlesCompose.kt
PRUNE_DONE guard-baseline: 清理 2 条
```
## tail
```
   > Kotlin compiler: CANNOT_INFER_PARAMETER_TYPE
       Kotlin compiler error
         Cannot infer type for type parameter 'T'. Specify it explicitly.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/di/appModule.kt:659

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 2m 26s
164 actionable tasks: 89 executed, 75 from cache
::endgroup::
```
