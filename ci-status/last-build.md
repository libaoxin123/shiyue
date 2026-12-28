run: 52299628589
result: failure
time: 2026-12-28T12:57:28Z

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
PRUNE_SAME miuix-wrapper: 找不到锚点（可能已收敛）
PRUNE_SAME mochi-scroll-local: 已存在
PRUNE_DEL CouiTheme.kt
PRUNE_DEL MochiTheme.kt
PRUNE_DEL OxygenTheme.kt
PRUNE_SUMMARY 改动 5 处，warnings=[]
PRUNE_DONE 批次 9c 已提交
=== prune-batch9d.py ===
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
PRUNE_SAME glass-top-app-bar: 已无引擎分支
PRUNE_SAME glass-small-top-app-bar: 已是目标状态
PRUNE_SAME glass-medium-top-app-bar: 已无引擎分支
PRUNE_EDIT medium-scroll-behavior
PRUNE_SUMMARY 改动 1 处，warnings=[]
Traceback (most recent call last):
  File "/home/runner/work/shiyue/shiyue/scripts/prune-batch9d.py", line 172, in <module>
    subprocess.run(["git", "commit", "-m", "prune(batch9d): 顶栏族收敛为单一 Material 实现"], check=True)
    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['git', 'commit', '-m', 'prune(batch9d): 顶栏族收敛为单一 Material 实现']' returned non-zero exit status 1.
```
## tail
```
no build log
```
