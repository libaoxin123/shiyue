#!/usr/bin/env python3
"""拾阅裁剪批次 4：移除 AI 聊天页。

保留（阅读页还在用）：
  - ui/ai/chat/AiChatContract.kt（AiChatMessageUi 数据模型）
  - ui/ai/chat/AiChatMessageParts.kt（AiThinkingStep / AiMessagePartBlock / groupMessageParts）
  - ui/ai/chat/AiGeneratedMessageContent.kt
  - ui/ai/chat/AiThinkingCard.kt
  - ui/ai/AiReasoningLevelControl.kt
  它们被章节摘要sheet / AI润色sheet / AI清洗sheet / 有声书AI配音sheet / 漫画翻译诊断sheet 复用，
  以及全部 data/domain 层（AiChatRepository、AiChatRunManager 等）。

删除：
  - AI 聊天页 4 文件（AiChatScreen/ViewModel/ReasoningCard/ThinkingStepsCard）
  - AiTaskResultSheet.kt
  AI 设置页（ui/config/ai/**）留到下一批，需连 SettingsSearchPage 分支一起改。

入口：阅读菜单摘掉 "ai_chat" 按钮；导航 MainRouteAiChat 改占位（保留路由键）。
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
changed = []
warnings = []

NAV = "app/src/main/java/io/legado/app/ui/main/MainNavGraph.kt"
KOIN = "app/src/main/java/io/legado/app/di/appModule.kt"
CONTRACT = "app/src/main/java/io/legado/app/ui/book/read/ReadBookContract.kt"
DEFS = "app/src/main/java/io/legado/app/ui/book/read/ReadMenuActionDefs.kt"
MORE = "app/src/main/java/io/legado/app/ui/book/read/sheet/ReaderMoreActionsSheet.kt"


def patch(path, fn, label):
    p = ROOT / path
    if not p.is_file():
        print(f"PRUNE_SKIP {label}: {path} 不存在")
        return False
    src = p.read_text(encoding="utf-8")
    out = fn(src)
    if out is None:
        print(f"PRUNE_WARN {label}: 在 {path} 找不到锚点（跳过，由编译报错暴露）")
        warnings.append(label)
        return False
    if out == src:
        print(f"PRUNE_SAME {label}: {path} 已是目标状态")
        return False
    p.write_text(out, encoding="utf-8")
    print(f"PRUNE_EDIT {label}: {path}")
    changed.append(label)
    return True


# ---------- 导航 ----------
def stub_entry(src, route):
    head = f"entry<{route}> {{"
    i = src.find(head)
    if i < 0:
        print(f"PRUNE_WARN nav-{route}: 找不到")
        warnings.append(f"nav-{route}")
        return src
    if src[i:].startswith(head + "\n        LaunchedEffect"):
        print(f"PRUNE_SAME nav-{route}: 已是占位")
        return src
    lines = src[i:].splitlines(True)
    end = None
    for idx in range(1, len(lines)):
        if lines[idx].rstrip("\n") == "    }":
            end = idx
            break
    if end is None:
        print(f"PRUNE_WARN nav-{route}: 找不到块尾")
        warnings.append(f"nav-{route}")
        return src
    print(f"PRUNE_ROUTE nav: {route} 原块 {end} 行")
    stub = (
        "// 拾阅：AI 聊天页已移除，保留路由键占位\n"
        "    entry<%s> {\n"
        "        LaunchedEffect(Unit) { onNavigateBack() }\n"
        "    }\n" % route
    )
    return src[:i] + stub + "".join(lines[end + 1:])


def patch_nav(src):
    out = stub_entry(src, "MainRouteAiChat")
    keep = (
        "import io.legado.app.ui.ai.chat.AiChatRouteScreen",
        "import io.legado.app.domain.model.AiChatReadingContext",
    )
    return "".join(l for l in out.splitlines(True) if not l.startswith(keep))


patch(NAV, patch_nav, "nav-aichat")


# ---------- Koin ----------
def patch_koin(src):
    lines = src.splitlines(True)
    keep = []
    hit = False
    for line in lines:
        s = line.strip()
        if "AiChatViewModel" in s and (s.startswith("import ") or s.startswith("viewModelOf(")):
            print(f"PRUNE_LINE koin: {s}")
            hit = True
            continue
        keep.append(line)
    if not hit:
        return src
    return "".join(keep)


patch(KOIN, patch_koin, "koin-aichat")


# ---------- 阅读菜单 ----------
def patch_contract(src):
    out = src
    a = 'internal val ReadBookButtonIds = listOf(\n    "ai_chat",\n'
    if a in out:
        out = out.replace(a, 'internal val ReadBookButtonIds = listOf(\n', 1)
        print("PRUNE_EDIT contract: ReadBookButtonIds 去掉 ai_chat")
    b = '    "ai_chat", "edit_content", "add_bookmark",'
    if b in out:
        out = out.replace(b, '    "edit_content", "add_bookmark",', 1)
        print("PRUNE_EDIT contract: MoreActionIds 去掉 ai_chat")
    return out


patch(CONTRACT, patch_contract, "contract-ai_chat")


def patch_defs(src):
    out = src
    button = (
        "    ReadMenuButtonInfo(\n"
        '        "ai_chat",\n'
        "        Icons.AutoMirrored.Filled.Chat,\n"
        "        context.getString(R.string.ai_chat),\n"
        "    ),\n"
    )
    if button in out:
        out = out.replace(button, "", 1)
        print("PRUNE_EDIT defs: 去掉 ai_chat 图标定义")
    action = (
        '        def("ai_chat") {\n'
        "            onIntent(ReadBookIntent.OpenAiChat)\n"
        "        },\n"
    )
    if action in out:
        out = out.replace(action, "", 1)
        print("PRUNE_EDIT defs: 去掉 ai_chat 动作")
    return out


patch(DEFS, patch_defs, "defs-ai_chat")


def patch_more(src):
    spec = (
        "    MoreActionSpec(\n"
        '        "ai_chat", stringResource(R.string.ai_chat), Icons.AutoMirrored.Filled.Chat,\n'
        "        onClick = { dispatch(ReadBookIntent.OpenAiChat) }),\n"
    )
    if spec not in src:
        return src
    print("PRUNE_EDIT more: 去掉 ai_chat 更多菜单项")
    return src.replace(spec, "", 1)


patch(MORE, patch_more, "more-ai_chat")


# ---------- 删除文件 ----------
DEL = [
    "app/src/main/java/io/legado/app/ui/ai/AiTaskResultSheet.kt",
    "app/src/main/java/io/legado/app/ui/ai/chat/AiChatScreen.kt",
    "app/src/main/java/io/legado/app/ui/ai/chat/AiChatViewModel.kt",
    "app/src/main/java/io/legado/app/ui/ai/chat/AiReasoningCard.kt",
    "app/src/main/java/io/legado/app/ui/ai/chat/AiThinkingStepsCard.kt",
]
removed = []
for rel in DEL:
    p = ROOT / rel
    if not p.exists():
        print(f"PRUNE_SAME rm-ai: {rel} 已不存在")
        continue
    subprocess.run(["git", "rm", "-q", rel], check=True)
    print(f"PRUNE_RM rm-ai: {rel}")
    removed.append(rel)

print(f"PRUNE_SUMMARY 改动 {len(changed)} 处，删除 {len(removed)} 文件，warnings={warnings}")

if not changed and not removed:
    print("PRUNE_NOOP 没有需要改动的文件")
    raise SystemExit(0)

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    ["git", "config", "user.email",
     "41898282+github-actions[bot]@users.noreply.github.com"],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(
    ["git", "commit", "-m", "prune(batch4): 移除 AI 聊天页（保留阅读页 AI 摘要/润色组件）"],
    check=True,
)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 4 已提交")
