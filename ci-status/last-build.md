run: 52258591838
result: success
time: 2026-12-28T08:49:09Z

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
```
## prune log
```
PRUNE_NOOP 没有需要改动的文件
PRUNE_SAME nav-MainRouteAiChat: 已是占位
PRUNE_SAME nav-aichat: app/src/main/java/io/legado/app/ui/main/MainNavGraph.kt 已是目标状态
PRUNE_SAME koin-aichat: app/src/main/java/io/legado/app/di/appModule.kt 已是目标状态
PRUNE_SAME contract-ai_chat: app/src/main/java/io/legado/app/ui/book/read/ReadBookContract.kt 已是目标状态
PRUNE_SAME defs-ai_chat: app/src/main/java/io/legado/app/ui/book/read/ReadMenuActionDefs.kt 已是目标状态
PRUNE_SAME more-ai_chat: app/src/main/java/io/legado/app/ui/book/read/sheet/ReaderMoreActionsSheet.kt 已是目标状态
PRUNE_SAME rm-ai: app/src/main/java/io/legado/app/ui/ai/AiTaskResultSheet.kt 已不存在
PRUNE_SAME rm-ai: app/src/main/java/io/legado/app/ui/ai/chat/AiChatScreen.kt 已不存在
PRUNE_SAME rm-ai: app/src/main/java/io/legado/app/ui/ai/chat/AiChatViewModel.kt 已不存在
PRUNE_SAME rm-ai: app/src/main/java/io/legado/app/ui/ai/chat/AiReasoningCard.kt 已不存在
PRUNE_SAME rm-ai: app/src/main/java/io/legado/app/ui/ai/chat/AiThinkingStepsCard.kt 已不存在
PRUNE_SUMMARY 改动 0 处，删除 0 文件，warnings=[]
PRUNE_NOOP 没有需要改动的文件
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
> Task :app:compressAppCoreDebugJavaRes
> Task :app:mergeAppCoreDebugJavaResource
> Task :app:dexBuilderAppCoreDebug
> Task :app:mergeProjectDexAppCoreDebug
> Task :app:packageAppCoreDebug
> Task :app:createAppCoreDebugApkListingFileRedirect
> Task :app:assembleAppCoreDebug
gradle/actions: Writing build results to /home/runner/work/_temp/.gradle-actions/build-results/__run_8-1798447360334.json

[Incubating] Problems report is available at: file:///home/runner/work/shiyue/shiyue/build/reports/problems/problems-report.html

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD SUCCESSFUL in 6m 20s
171 actionable tasks: 96 executed, 75 from cache
::endgroup::
```
