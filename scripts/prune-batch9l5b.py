#!/usr/bin/env python3
"""批次 9l5b：摘掉 MochiSheetLayout 与 windowPresentation 两个引擎专用参数。

9l5a 之后 `AppModalBottomSheet` 只剩 M3 一条路径：`MochiSheetLayout` 枚举没人读，
`windowPresentation` 也没人判断。这里把枚举、两处参数、7 个调用点的实参和
`OptionSheet` / `ColorPickerSheet` 里的说明一起删掉，调用点行为不变。
"""
import glob
import subprocess
import sys

ROOT = "app/src/main/java"
MODAL = ROOT + "/io/legado/app/ui/widget/components/modalBottomSheet/AppModalBottomSheet.kt"

LINE_PATTERNS = (
    "mochiLayout = MochiSheetLayout.{},",
    "mochiLayout: MochiSheetLayout = MochiSheetLayout.{},",
    "mochiLayout = mochiLayout,",
    "mochiLayout = if (scrollable) MochiSheetLayout.HalfScreen else MochiSheetLayout.Compact,",
    "import io.legado.app.ui.widget.components.modalBottomSheet.MochiSheetLayout",
    "windowPresentation = true,",
    "windowPresentation = windowPresentation,",
    "windowPresentation: Boolean = false,",
)

TEXT_BLOCKS = (
    "    /**\n"
    "     * 为 true 时由本容器接管垂直滚动，并在 Mochi 引擎切到 [MochiSheetLayout.HalfScreen]\n"
    "     * 避免与 Compact 默认的 MochiSheetContent 发生嵌套滚动冲突。\n"
    "     * 默认保持 false + [MochiSheetLayout.Compact]，不影响现有调用方布局与行为。\n"
    "     */\n",
    " * @param windowPresentation 调用点位于独立窗口（如划词浮层 Popup）时置 true，强制面板用\n"
    " * 独立窗口呈现，避免被该窗口盖住；见 [AppModalBottomSheet]。\n",
    "/**\n * 各引擎共用的模态面板入口。\n *\n */\n",
    " * @param windowPresentation 是否必须用独立窗口（Dialog）呈现。Miuix 玻璃面板与 Mochi 面板都画在\n"
    " * 宿主 Activity 的层内，调用点如果本身位于独立窗口（如划词浮层 Popup），面板会落到该窗口之下\n"
    " * 并被它吃掉触摸；此时置 true 强制窗口级呈现，与非浮动引擎的 M3 Dialog 行为一致。\n",
)


KDOC_NEW = "/**\n * 模态面板入口（Material 3）。\n */\n"


def match_brace(text, i):
    depth = 0
    j = i
    while j < len(text):
        c = text[j]
        if c == '"':
            j += 1
            while j < len(text):
                if text[j] == "\\":
                    j += 2
                    continue
                if text[j] == '"':
                    break
                j += 1
            j += 1
            continue
        if text.startswith("//", j):
            k = text.find("\n", j)
            j = len(text) if k < 0 else k
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


def main() -> int:
    files = [MODAL] + sorted(
        glob.glob(ROOT + "/**/*.kt", recursive=True)
    )
    seen = set()
    removed = 0
    touched = []
    for path in files:
        if path in seen:
            continue
        seen.add(path)
        try:
            text = open(path, encoding="utf-8").read()
        except OSError:
            continue
        if "mochiLayout" not in text and "MochiSheetLayout" not in text \
                and "windowPresentation" not in text:
            continue
        lines = text.split("\n")
        kept = []
        for line in lines:
            stripped = line.strip()
            drop = False
            for pat in LINE_PATTERNS:
                if "{}" in pat:
                    if stripped.startswith(pat.split("{}")[0]) and \
                            stripped.endswith(pat.split("{}")[1]) and "MochiSheetLayout." in stripped:
                        drop = True
                        break
                elif stripped == pat:
                    drop = True
                    break
            if drop:
                removed += 1
                continue
            kept.append(line)
        text = "\n".join(kept)
        for block in TEXT_BLOCKS:
            if block in text:
                text = text.replace(block, "", 1)
        if path == MODAL and "enum class MochiSheetLayout {" in text:
            i = text.find("enum class MochiSheetLayout {")
            brace = text.find("{", i)
            close = match_brace(text, brace)
            if close < 0:
                print("PRUNE_WARN 9l5b: 枚举大括号不配对，跳过")
                return 1
            start = i
            while start > 0 and text[start - 1] != "\n":
                start -= 1
            end = close + 1
            while end < len(text) and text[end] == "\n":
                end += 1
            text = text[:start] + text[end:]
        if path == MODAL:
            kdoc_old = "/**\n * 各引擎共用的模态面板入口。\n *\n */\n"
            if kdoc_old in text:
                text = text.replace(kdoc_old, KDOC_NEW, 1)
        text = text.replace("\n\n\n", "\n\n")
        open(path, "w", encoding="utf-8").write(text)
        touched.append(path)
    if not touched:
        print("PRUNE_SAME 9l5b: 已无 MochiSheetLayout / windowPresentation")
        return 0
    for path in glob.glob(ROOT + "/**/*.kt", recursive=True):
        body = open(path, encoding="utf-8").read()
        for k in ("mochiLayout", "MochiSheetLayout", "windowPresentation"):
            if k in body:
                print(f"PRUNE_WARN 9l5b: {path} 仍有 {k}，跳过")
                return 1
    print(f"PRUNE_9L5B: 改动 {len(touched)} 文件，删 {removed} 行参数/import")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l5b): 摘掉 MochiSheetLayout / windowPresentation"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
