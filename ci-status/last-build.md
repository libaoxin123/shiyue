run: 52483663063
result: failure
time: 2026-12-29T08:52:50Z

## apk sizes
```
```
## error excerpt
```
/tmp/prune.log:Traceback (most recent call last):
/tmp/prune.log-  File "/home/runner/work/shiyue/shiyue/scripts/prune-batch9d.py", line 172, in <module>
/tmp/prune.log-    subprocess.run(["git", "commit", "-m", "prune(batch9d): 顶栏族收敛为单一 Material 实现"], check=True)
/tmp/prune.log-    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/prune.log-  File "/usr/lib/python3.14/subprocess.py", line 578, in run
/tmp/prune.log-    raise CalledProcessError(retcode, process.args,
/tmp/prune.log-                             output=stdout, stderr=stderr)
/tmp/prune.log-subprocess.CalledProcessError: Command '['git', 'commit', '-m', 'prune(batch9d): 顶栏族收敛为单一 Material 实现']' returned non-zero exit status 1.
/tmp/prune.log-PRUNE_INFO prune-batch9d.py: 无新改动（幂等重跑），继续
/tmp/prune.log-=== prune-batch9e.py ===
/tmp/prune.log-PRUNE_SAME app-icons: 已是 Material 单实现
/tmp/prune.log-PRUNE_SAME adaptive-padding: 已无引擎分支
/tmp/prune.log-PRUNE_SUMMARY 改动 0 处，warnings=[]
/tmp/prune.log-=== prune-batch9g.py ===
/tmp/prune.log-PRUNE_SAME 9g: ui/widget/components/IconSwitch.kt
/tmp/prune.log-PRUNE_SAME 9g: ui/widget/components/checkBox/AppCheckbox.kt
/tmp/prune.log-PRUNE_SAME 9g: ui/widget/components/button/AppButton.kt
/tmp/prune.log-PRUNE_SAME 9g: 控件 when 已收敛
/tmp/prune.log-=== prune-batch9h-repair.py ===
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/AppFloatingActionButton.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt
/tmp/prune.log-CONFLICT (content): Merge conflict in app/src/main/java/io/legado/app/ui/widget/components/AppScaffold.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/AppTextField.kt
/tmp/prune.log-CONFLICT (content): Merge conflict in app/src/main/java/io/legado/app/ui/widget/components/AppTextField.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/SelectionBottomBar.kt
/tmp/prune.log-CONFLICT (content): Merge conflict in app/src/main/java/io/legado/app/ui/widget/components/SelectionBottomBar.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/SplicedColumnGroup.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/card/SelectionItemCard.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/card/SettingCard.kt
/tmp/prune.log-Auto-merging app/src/main/java/io/legado/app/ui/widget/components/menu/AppActionMenu.kt
/tmp/prune.log-CONFLICT (content): Merge conflict in app/src/main/java/io/legado/app/ui/widget/components/menu/AppActionMenu.kt
--
/tmp/build.log:e: org.jetbrains.kotlin.codegen.CompilationException: Back-end (JVM) Internal error: Couldn't transform method node:
/tmp/build.log-<init> (Ljava/lang/String;ZZLjava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;IIZIIIIIIIIIIIIIZFZFIIZIIZZIIIIFZLjava/lang/String;ZZZZZZLjava/lang/String;Ljava/lang/String;ZILjava/lang/String;Ljava/lang/String;IILjava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;ZIIZFFIZIZZLjava/lang/String;Ljava/lang/String;ZZLjava/lang/String;IIILkotlin/jvm/internal/DefaultConstructorMarker;)V:
/tmp/build.log-   L0
/tmp/build.log-    LINENUMBER 3 L0
/tmp/build.log-    ILOAD 77
/tmp/build.log-    ICONST_1
/tmp/build.log-    IAND
/tmp/build.log-    IFEQ L1
/tmp/build.log-   L2
/tmp/build.log-    LINENUMBER 4 L2
/tmp/build.log-    LDC "0"
/tmp/build.log-    ASTORE 1
/tmp/build.log-   L1
```
## prune warn
```
PRUNE_WARN info-knowledge: 在 app/src/main/java/io/legado/app/ui/book/info/BookInfoScreen.kt 找不到锚点（跳过，由编译报错暴露）
PRUNE_WARN nav-MainRouteSettingsAi: 找不到锚点
PRUNE_WARN nav-MainRouteSettingsAiSummary: 找不到锚点
PRUNE_WARN nav-MainRouteSettingsAiPrompt: 找不到锚点
PRUNE_WARN nav-MainRouteSettingsAiProviderEdit: 找不到锚点
```
## prune log
```
=== prune-batch9l6c.py ===
Traceback (most recent call last):
  File "/home/runner/work/shiyue/shiyue/scripts/prune-batch9l6c.py", line 190, in <module>
    sys.exit(main())
             ~~~~^^
  File "/home/runner/work/shiyue/shiyue/scripts/prune-batch9l6c.py", line 117, in main
    before_effects = open(EFFECTS, encoding="utf-8").read()
                     ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'app/src/main/java/io/legado/app/ui/theme/MiuixBarEffects.kt'
PRUNE_INFO prune-batch9l6c.py: 无新改动（幂等重跑），继续
=== prune-batch9l6d.py ===
PRUNE_SAME 9l6d: 弹层族已收敛
=== prune-empty-koin.py ===
PRUNE_EMPTY koin: viewModel { (bookUrl: String, characterId: String?) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String, entryId: String?) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String) ->
PRUNE_EMPTY koin: viewModel { (bookUrl: String, eventId: String?) ->
PRUNE_DONE empty-koin: 清理 7 个空块
=== prune-guard-baseline.py ===
PRUNE_BASELINE guard: 移除已删文件基线 io/legado/app/ui/config/CheckSourceConfig.kt
PRUNE_BASELINE guard: 移除已删文件基线 io/legado/app/ui/rss/article/RssArticlesCompose.kt
PRUNE_DONE guard-baseline: 清理 2 条
```
## tail
```
         	at org.jetbrains.kotlin.cli.common.CLICompiler.exec(CLICompiler.kt:146)
         	at org.jetbrains.kotlin.incremental.IncrementalJvmCompilerRunnerBase.runCompiler(IncrementalJvmCompilerRunnerBase.kt:222)
         	at org.jetbrains.kotlin.incremental.IncrementalJvmCompilerRunnerBase.runCompiler(IncrementalJvmCompilerRunnerBase.kt:53)

* Try:
> Run with --stacktrace option to get the stack trace.
> Run with --info or --debug option to get more log output.
> Run with --scan to get full insights from a Build Scan (powered by Develocity).
> Get more help at https://help.gradle.org.
==============================================================================

Deprecated Gradle features were used in this build, making it incompatible with Gradle 10.

You can use '--warning-mode all' to show the individual deprecation warnings and determine if they come from your own scripts or plugins.

For more on this, please refer to https://docs.gradle.org/9.8.0/userguide/command_line_interface.html#sec:command_line_warnings in the Gradle documentation.

BUILD FAILED in 9m 3s
256 actionable tasks: 180 executed, 76 from cache
::endgroup::
```
