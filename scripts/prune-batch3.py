#!/usr/bin/env python3
"""拾阅裁剪批次 3：移除知识图谱（角色 / 人物关系 / 设定集 / 事件）。

保留：
  - 数据层（BookCharacterProfile/Event/Relation/BookKnowledgeEntry 实体、DAO、
    Repository、IdentifyBookCharactersUseCase）：Room schema 不变，避免迁移。
  - CharacterAvatarImage / CharacterAvatarCropDialog / CharacterAvatarSourceSheet：
    有声书角色配音页复用头像裁剪与保存能力。

删除：7 个页面（角色详情/列表、人物关系网、设定集列表/详情、事件列表/详情）
及其 ViewModel、Contract、共享组件，共 19 个文件。

入口：书籍详情页的「知识图谱」区块整块不再渲染；编辑页的角色/关系/设定集/事件
四宫格卡片一并摘掉（函数参数保留默认值，避免动调用图）。
导航：7 个路由条目改占位（保留路由键）。
"""
import pathlib
import subprocess

ROOT = pathlib.Path(".")
changed = []
warnings = []

NAV = "app/src/main/java/io/legado/app/ui/main/MainNavGraph.kt"
KOIN = "app/src/main/java/io/legado/app/di/appModule.kt"
INFO = "app/src/main/java/io/legado/app/ui/book/info/BookInfoScreen.kt"
EDIT = "app/src/main/java/io/legado/app/ui/book/info/edit/BookInfoEditScreen.kt"

ROUTES = [
    "MainRouteBookCharacterDetail",
    "MainRouteBookCharacterNetwork",
    "MainRouteBookCharacterList",
    "MainRouteBookKnowledgeList",
    "MainRouteBookKnowledgeDetail",
    "MainRouteBookEventList",
    "MainRouteBookEventDetail",
]
VMS = [
    "BookCharacterDetailViewModel",
    "BookCharacterListViewModel",
    "BookCharacterNetworkViewModel",
    "BookEventDetailViewModel",
    "BookEventListViewModel",
    "BookKnowledgeDetailViewModel",
    "BookKnowledgeListViewModel",
]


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


def stub_entry(src, route):
    head = f"entry<{route}> {{"
    i = src.find(head)
    if i < 0:
        print(f"PRUNE_WARN nav-{route}: 找不到")
        warnings.append(f"nav-{route}")
        return src
    if src[i : i + len(head) + 60].startswith("entry<%s> {\n        LaunchedEffect" % route):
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
        "// 拾阅：知识图谱（角色/关系/设定集/事件）已移除，保留路由键占位\n"
        "    entry<%s> {\n"
        "        LaunchedEffect(Unit) { onNavigateBack() }\n"
        "    }\n" % route
    )
    return src[:i] + stub + "".join(lines[end + 1 :])


def patch_nav(src):
    out = src
    for route in ROUTES:
        out = stub_entry(out, route)
    return "".join(
        l
        for l in out.splitlines(True)
        if not l.startswith("import io.legado.app.ui.book.knowledge.")
    )


patch(NAV, patch_nav, "nav-knowledge")


def patch_koin(src):
    if not any(v in src for v in VMS):
        return src
    lines = src.splitlines(True)
    drop = set()
    i = 0
    while i < len(lines):
        line = lines[i]
        if any(v in line for v in VMS):
            stripped = line.strip()
            if stripped.startswith("import ") or stripped.startswith("viewModelOf("):
                print(f"PRUNE_LINE koin: {stripped}")
                drop.add(i)
                i += 1
                continue
            open_idx = None
            for idx in range(i, max(i - 8, -1), -1):
                if lines[idx].strip().startswith("viewModel {"):
                    open_idx = idx
                    break
            close_idx = None
            if open_idx is not None:
                o_indent = len(lines[open_idx]) - len(lines[open_idx].lstrip(" "))
                for idx in range(i, min(i + 12, len(lines))):
                    if lines[idx].rstrip("\n") == " " * o_indent + "}":
                        close_idx = idx
                        break
            if open_idx is None or close_idx is None:
                print(f"PRUNE_WARN koin: 无法定位注册块 {stripped}")
                warnings.append(f"koin-{stripped}")
                drop.add(i)
                i += 1
                continue
            print(f"PRUNE_BLOCK koin: viewModel 块 {close_idx - open_idx + 1} 行 ({stripped})")
            for idx in range(open_idx, close_idx + 1):
                drop.add(idx)
            i = close_idx + 1
            continue
        i += 1
    return "".join(l for idx, l in enumerate(lines) if idx not in drop)


patch(KOIN, patch_koin, "koin-knowledge")


def patch_info(src):
    """书籍详情页：整块不再渲染知识图谱区块。"""
    lines = src.splitlines(True)
    target = None
    for idx, line in enumerate(lines):
        if "BookInfoCharacters(" in line and "private fun" not in line:
            target = idx
            break
    if target is None:
        return None
    start = None
    for idx in range(target, max(target - 12, 0), -1):
        if lines[idx].strip() == "if (":
            start = idx
            break
    if start is None:
        return None
    indent = len(lines[start]) - len(lines[start].lstrip(" "))
    end = None
    for idx in range(target, len(lines)):
        if lines[idx].rstrip("\n") == " " * indent + "}":
            end = idx
            break
    if end is None:
        return None
    print(f"PRUNE_BLOCK info: 知识图谱区块 {end - start + 1} 行")
    return "".join(lines[:start] + lines[end + 1 :])


patch(INFO, patch_info, "info-knowledge")


def patch_edit(src):
    """编辑页：摘掉知识图谱四宫格卡片（函数参数保留默认值，不动调用图）。"""
    if "BookKnowledgeEditCard(" not in src:
        return src
    lines = src.splitlines(True)
    out = []
    i = 0
    removed_call = False
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("BookKnowledgeEditCard("):
            indent = len(line) - len(line.lstrip(" "))
            end = None
            for idx in range(i + 1, len(lines)):
                if lines[idx].rstrip("\n") == " " * indent + ")":
                    end = idx
                    break
            if end is None:
                return None
            print(f"PRUNE_BLOCK edit: 卡片调用 {end - i + 1} 行")
            i = end + 1
            removed_call = True
            if i < len(lines) and "Spacer(modifier = Modifier.height(16.dp))" in lines[i]:
                i += 1
            continue
        if line.startswith("private fun BookKnowledgeEditCard("):
            end = None
            for idx in range(i, len(lines)):
                if lines[idx].rstrip("\n") == "}":
                    end = idx
                    break
            if end is None:
                return None
            if out and out[-1].strip() == "@Composable":
                out.pop()
                print(f"PRUNE_BLOCK edit: 卡片实现(含注解) {end - i + 2} 行")
            else:
                print(f"PRUNE_BLOCK edit: 卡片实现 {end - i + 1} 行")
            i = end + 1
            continue
        out.append(line)
        i += 1
    if not removed_call:
        return None
    return "".join(out)


patch(EDIT, patch_edit, "edit-knowledge")


DEL = [
    "BookCharacterDetailScreen.kt",
    "BookCharacterDetailViewModel.kt",
    "BookCharacterListContract.kt",
    "BookCharacterListScreen.kt",
    "BookCharacterListViewModel.kt",
    "BookCharacterNetworkScreen.kt",
    "BookCharacterNetworkViewModel.kt",
    "BookEventDetailScreen.kt",
    "BookEventDetailViewModel.kt",
    "BookEventListContract.kt",
    "BookEventListScreen.kt",
    "BookEventListViewModel.kt",
    "BookKnowledgeContract.kt",
    "BookKnowledgeDetailScreen.kt",
    "BookKnowledgeDetailViewModel.kt",
    "BookKnowledgeListContract.kt",
    "BookKnowledgeListScreen.kt",
    "BookKnowledgeListViewModel.kt",
    "KnowledgeSharedComponents.kt",
]
removed = []
for name in DEL:
    rel = "app/src/main/java/io/legado/app/ui/book/knowledge/" + name
    p = ROOT / rel
    if not p.exists():
        print(f"PRUNE_SAME rm-knowledge: {name} 已不存在")
        continue
    subprocess.run(["git", "rm", "-q", rel], check=True)
    print(f"PRUNE_RM rm-knowledge: {name}")
    removed.append(rel)

print(f"PRUNE_SUMMARY 改动 {len(changed)} 处，删除 {len(removed)} 文件，warnings={warnings}")

if not changed and not removed:
    print("PRUNE_NOOP 没有需要改动的文件")
    raise SystemExit(0)

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    [
        "git",
        "config",
        "user.email",
        "41898282+github-actions[bot]@users.noreply.github.com",
    ],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(
    ["git", "commit", "-m", "prune(batch3): 移除知识图谱页面与入口（保留数据层与头像工具）"],
    check=True,
)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 3 已提交")
