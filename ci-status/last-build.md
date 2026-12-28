run: 52289118545
result: failure
time: 2026-12-28T11:56:48Z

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
/tmp/build.log:e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/book/info/BookInfoScreen.kt:133:31 Unresolved reference 'animateColorSchemeAsState'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/book/info/BookInfoScreen.kt:693:49 Unresolved reference 'animateColorSchemeAsState' on receiver of type 'ColorScheme'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/theme/ThemeColorSchemeOverride.kt:118:32 Cannot infer type for type parameter 'T'. Specify it explicitly.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/theme/ThemeColorSchemeOverride.kt:119:37 Unresolved reference 'toMiuixMonetMode' on receiver of type 'ColorSchemeMode'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt:47:31 Unresolved reference 'LocalMochiScrollBlurProgress'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt:195:9 Unresolved reference 'LocalMochiScrollBlurProgress'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/GlassDefaults.kt:10:31 Unresolved reference 'LocalMochiScrollBlurProgress'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/GlassDefaults.kt:26:36 Unresolved reference 'LocalMochiScrollBlurProgress'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/mochi/MochiTitleBar.kt:34:31 Unresolved reference 'LocalMochiScrollBlurProgress'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/mochi/MochiTitleBar.kt:63:26 Unresolved reference 'LocalMochiScrollBlurProgress'.
/tmp/build.log-e: file:///home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/widget/components/mochi/MochiTitleBar.kt:127:22 Unresolved reference 'LocalMochiScrollBlurProgress'.
/tmp/build.log-
/tmp/build.log-> Task :app:compileAppCoreDebugKotlin FAILED
```
## prune log
```
 delete mode 100644 app/src/main/java/io/legado/app/ui/theme/OxygenTheme.kt
From https://github.com/libaoxin123/shiyue
 * branch            main       -> FETCH_HEAD
Current branch main is up to date.
To https://github.com/libaoxin123/shiyue
   8e68419..f6577cb  HEAD -> main
PRUNE_EDIT app-theme
PRUNE_EDIT theme-override
PRUNE_EDIT theme-engine
PRUNE_SUMMARY 改动 3 处，warnings=[]
PRUNE_DEL app/src/main/java/io/legado/app/ui/theme/CouiTheme.kt
PRUNE_DEL app/src/main/java/io/legado/app/ui/theme/MochiTheme.kt
PRUNE_DEL app/src/main/java/io/legado/app/ui/theme/OxygenTheme.kt
PRUNE_DONE 批次 9a 已提交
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
         Unresolved reference 'animateColorSchemeAsState'.
         Location: /home/runner/work/shiyue/shiyue/app/src/main/java/io/legado/app/ui/book/info/BookInfoScreen.kt:133

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 2m 21s
164 actionable tasks: 89 executed, 75 from cache
::endgroup::
```
