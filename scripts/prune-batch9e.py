#!/usr/bin/env python3
"""拾阅批次 9e：组件基座收敛（图标 + 自适应边距）。

- AppIcons.kt：30 处 `when (engine)` 全部折叠为 Material 图标，删掉 engine 属性
- AdaptivePadding.kt：`if (composeEngine == Miuix) A else B` 折叠为 B，when 分支同理
"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(".")
WIDGET = "app/src/main/java/io/legado/app/ui/widget/components/"
THEME = "app/src/main/java/io/legado/app/ui/theme/"
changed, warnings = [], []


def match_brace(text, start):
    i = text.find("{", start)
    if i < 0:
        return -1
    depth = 0
    for idx in range(i, len(text)):
        ch = text[idx]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return idx + 1
    return -1


def collapse_when(path, subject, label):
    """把 `when (subject) { ... else -> X }` 折叠成 X，保留 else 分支原样。"""
    p = ROOT / path
    if not p.is_file():
        print(f"PRUNE_WARN {label}: 文件不存在")
        warnings.append(label)
        return 0
    src = p.read_text(encoding="utf-8")
    n = 0
    while True:
        i = src.find(f"when ({subject}) {{")
        if i < 0:
            break
        end = match_brace(src, i)
        if end < 0:
            print(f"PRUNE_WARN {label}: when 括号配对失败")
            warnings.append(label)
            break
        block = src[i:end]
        m = re.search(r"else\s*->", block)
        if not m:
            print(f"PRUNE_WARN {label}: when 缺 else")
            warnings.append(label)
            break
        repl = block[m.end():block.rfind("}")].strip()
        src = src[:i] + repl + src[end:]
        n += 1
    if n:
        p.write_text(src, encoding="utf-8")
        print(f"PRUNE_EDIT {label}（折叠 {n} 处 when）")
        changed.append(label)
    else:
        print(f"PRUNE_SAME {label}")
    return n


def collapse_if_engine(path, label):
    """`if (composeEngine == ComposeEngine.X) A else B` → B（逐行处理）。"""
    p = ROOT / path
    if not p.is_file():
        print(f"PRUNE_WARN {label}: 文件不存在")
        warnings.append(label)
        return 0
    lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
    out, n = [], 0
    pat = re.compile(
        r"^(?P<prefix>.*?)if \(composeEngine == ComposeEngine\.\w+\)\s*"
        r"(?P<a>.+?)\s+else\s+(?P<b>.+?)\s*$"
    )
    for line in lines:
        stripped = line.rstrip("\r\n")
        m = pat.match(stripped)
        if m:
            out.append(m.group("prefix") + m.group("b") + "\n")
            n += 1
        elif re.match(r"^\s*composeEngine == ComposeEngine\.\w+ ->", stripped):
            n += 1  # when 里的引擎分支整行删除
            continue
        else:
            out.append(line)
    if n:
        p.write_text("".join(out), encoding="utf-8")
        print(f"PRUNE_EDIT {label}（处理 {n} 处引擎条件）")
        changed.append(label)
    else:
        print(f"PRUNE_SAME {label}")
    return n


collapse_when(WIDGET + "icon/AppIcons.kt", "engine", "app-icons")

p = ROOT / WIDGET / "icon/AppIcons.kt"
src = p.read_text(encoding="utf-8")
ENGINE_PROP = """    private val engine: ComposeEngine
        @Composable
        get() = LegadoTheme.composeEngine

"""
if ENGINE_PROP in src:
    src = src.replace(ENGINE_PROP, "")
    src = src.replace("import io.legado.app.ui.theme.ComposeEngine\n", "")
    if "LegadoTheme." not in src:
        src = src.replace("import io.legado.app.ui.theme.LegadoTheme\n", "")
    p.write_text(src, encoding="utf-8")
    print("PRUNE_EDIT app-icons-engine-prop")
    changed.append("app-icons-engine-prop")

collapse_when(THEME + "AdaptivePadding.kt", "composeEngine", "adaptive-padding-when")
collapse_if_engine(THEME + "AdaptivePadding.kt", "adaptive-padding-if")

p = ROOT / THEME / "AdaptivePadding.kt"
src = p.read_text(encoding="utf-8")
if "ComposeEngine." not in src and "import io.legado.app.ui.theme.LegadoTheme.composeEngine\n" in src:
    src = src.replace("import io.legado.app.ui.theme.LegadoTheme.composeEngine\n", "")
    p.write_text(src, encoding="utf-8")
    print("PRUNE_EDIT adaptive-padding-import")
    changed.append("adaptive-padding-import")

print(f"PRUNE_SUMMARY 改动 {len(changed)} 处，warnings={warnings}")
if not changed:
    raise SystemExit(0)

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(
    ["git", "config", "user.email",
     "41898282+github-actions[bot]@users.noreply.github.com"],
    check=True,
)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(["git", "commit", "-m", "prune(batch9e): 图标与自适应边距收敛为 Material"], check=True)
subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
print("PRUNE_DONE 批次 9e 已提交")
