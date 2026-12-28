run: 52257361634
result: failure
time: 2026-12-28T08:37:04Z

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
/tmp/prune.log-[main 6592d2f] prune(batch4): 移除 AI 聊天页（保留阅读页 AI 摘要/润色组件）
/tmp/prune.log- 11 files changed, 4 insertions(+), 2458 deletions(-)
/tmp/prune.log- delete mode 100644 app/src/main/java/io/legado/app/ui/ai/AiTaskResultSheet.kt
/tmp/prune.log- delete mode 100644 app/src/main/java/io/legado/app/ui/ai/chat/AiChatMessageParts.kt
/tmp/prune.log- delete mode 100644 app/src/main/java/io/legado/app/ui/ai/chat/AiChatScreen.kt
/tmp/prune.log- delete mode 100644 app/src/main/java/io/legado/app/ui/ai/chat/AiChatViewModel.kt
/tmp/prune.log- delete mode 100644 app/src/main/java/io/legado/app/ui/ai/chat/AiReasoningCard.kt
/tmp/prune.log- delete mode 100644 app/src/main/java/io/legado/app/ui/ai/chat/AiThinkingStepsCard.kt
--
/tmp/build.log:e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/feature/manga/translation/MangaTranslationDiagnosticsSheet.kt:23:33 Unresolved reference 'AiThinkingStep'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/feature/manga/translation/MangaTranslationDiagnosticsSheet.kt:140:33 Cannot infer type for type parameter 'E'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/feature/manga/translation/MangaTranslationDiagnosticsSheet.kt:140:33 Argument type mismatch: actual type is 'PersistentList<uninferred E (of fun <E> persistentListOf)>', but 'List<??? (Unresolved qualified name: AiThinkingStep)>' was expected.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/feature/manga/translation/MangaTranslationDiagnosticsSheet.kt:140:50 Unresolved reference 'AiThinkingStep'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/ai/chat/AiGeneratedMessageContent.kt:65:24 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/ai/chat/AiGeneratedMessageContent.kt:66:23 Unresolved reference 'groupMessageParts' on receiver of type 'ImmutableList<AiMessagePart>'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/ai/chat/AiGeneratedMessageContent.kt:68:26 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/ai/chat/AiGeneratedMessageContent.kt:70:31 Unresolved reference 'AiMessagePartBlock'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/ai/chat/AiGeneratedMessageContent.kt:71:24 Cannot infer type for value parameter 'block'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/ai/chat/AiGeneratedMessageContent.kt:71:39 Unresolved reference 'steps'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/ai/chat/AiGeneratedMessageContent.kt:71:62 Unresolved reference 'AiThinkingStep'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/ai/chat/AiGeneratedMessageContent.kt:73:21 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/ai/chat/AiGeneratedMessageContent.kt:75:31 Unresolved reference 'AiMessagePartBlock'.
```
## prune log
```
PRUNE_EDIT contract-ai_chat: app/src/main/java/io/legado/app/ui/book/read/ReadBookContract.kt
PRUNE_EDIT defs: 去掉 ai_chat 图标定义
PRUNE_EDIT defs: 去掉 ai_chat 动作
PRUNE_EDIT defs-ai_chat: app/src/main/java/io/legado/app/ui/book/read/ReadMenuActionDefs.kt
PRUNE_EDIT more: 去掉 ai_chat 更多菜单项
PRUNE_EDIT more-ai_chat: app/src/main/java/io/legado/app/ui/book/read/sheet/ReaderMoreActionsSheet.kt
PRUNE_RM rm-ai: app/src/main/java/io/legado/app/ui/ai/AiTaskResultSheet.kt
PRUNE_RM rm-ai: app/src/main/java/io/legado/app/ui/ai/chat/AiChatScreen.kt
PRUNE_RM rm-ai: app/src/main/java/io/legado/app/ui/ai/chat/AiChatViewModel.kt
PRUNE_RM rm-ai: app/src/main/java/io/legado/app/ui/ai/chat/AiChatMessageParts.kt
PRUNE_RM rm-ai: app/src/main/java/io/legado/app/ui/ai/chat/AiReasoningCard.kt
PRUNE_RM rm-ai: app/src/main/java/io/legado/app/ui/ai/chat/AiThinkingStepsCard.kt
PRUNE_SUMMARY 改动 5 处，删除 6 文件，warnings=[]
PRUNE_DONE 批次 4 已提交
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
   > Kotlin compiler: UNRESOLVED_IMPORT
       Kotlin compiler error
         Unresolved reference 'AiThinkingStep'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/feature/manga/translation/MangaTranslationDiagnosticsSheet.kt:23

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
