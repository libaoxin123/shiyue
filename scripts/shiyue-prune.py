#!/usr/bin/env python3
"""拾阅裁剪补丁：幂等、可反复执行。

每条操作用一个「调用块」定位：从 start_token 处的调用开始，括号配对找到块尾；
块内容包含 must_contain 才算命中。命中则整块删除（含缩进与行尾换行），
找不到命中视为已裁剪，直接跳过。

用法：仓库根目录 `python3 scripts/shiyue-prune.py`（CI 内自动提交）。
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def block_span(text: str, start_token: str, must_contain: str):
    """返回包含 start_token 且内容含 must_contain 的调用块的 (start, end)。"""
    search_from = 0
    while True:
        idx = text.find(start_token, search_from)
        if idx == -1:
            return None
        open_idx = text.find("(", idx)
        if open_idx == -1:
            return None
        depth = 0
        i = open_idx
        in_str = False
        end = -1
        while i < len(text):
            ch = text[i]
            if in_str:
                if ch == "\\":
                    i += 2
                    continue
                if ch == '"':
                    in_str = False
            elif ch == '"':
                in_str = True
            elif ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    end = i + 1
                    break
            i += 1
        if end != -1 and must_contain in text[idx:end]:
            return idx, end
        search_from = idx + 1


def drop_block(relpath: str, start_token: str, must_contain: str) -> str:
    path = ROOT / relpath
    if not path.is_file():
        return f"SKIP  missing        {relpath} :: {must_contain}"
    text = path.read_text(encoding="utf-8")
    span = block_span(text, start_token, must_contain)
    if span is None:
        return f"OK    already-pruned {relpath} :: {must_contain}"
    start, end = span
    line_start = text.rfind("\n", 0, start) + 1
    if text[line_start:start].strip() == "":
        start = line_start
    if end < len(text) and text[end] == "\n":
        end += 1
    path.write_text(text[:start] + text[end:], encoding="utf-8")
    return f"DONE  pruned         {relpath} :: {must_contain}"


# ===== 第 1 轮：入口精简（设置首页 / 我的页面） =====
SETTINGS = "app/src/main/java/io/legado/app/ui/config/ConfigNavScreen.kt"
MY = "app/src/main/java/io/legado/app/ui/main/my/MyScreen.kt"

OPS = [
    # 设置首页：去掉朗读、AI、翻译、实验室、气泡
    (SETTINGS, "ClickableSettingItem(", "onNavigateToReadAloud"),
    (SETTINGS, "ClickableSettingItem(", "onNavigateToAi"),
    (SETTINGS, "ClickableSettingItem(", "onNavigateToTranslation"),
    (SETTINGS, "ClickableSettingItem(", "onNavigateToLab"),
    (SETTINGS, "ClickableSettingItem(", "onNavigateToBubble"),
    # 我的：去掉 AI 对话入口与网络服务区块
    (MY, "ClickableSettingItem(", "onNavigateToChat"),
    (MY, "SplicedColumnGroup(", "WebServiceSettingBlock"),
]


def main() -> int:
    for relpath, token, must in OPS:
        print(drop_block(relpath, token, must))

    changed = subprocess.run(
        ["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.strip()
    if not changed:
        print("-- 无改动，跳过提交")
        return 0

    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], cwd=ROOT, check=True)
    subprocess.run(
        ["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(["git", "add", "-A"], cwd=ROOT, check=True)
    subprocess.run(["git", "commit", "-m", "prune: 入口精简（设置首页/我的页面）"], cwd=ROOT, check=True)
    subprocess.run(["git", "pull", "--rebase", "origin", "main"], cwd=ROOT, check=False)
    subprocess.run(["git", "push", "origin", "HEAD:main"], cwd=ROOT, check=False)
    print("-- 已提交并推送")
    return 0


if __name__ == "__main__":
    sys.exit(main())
