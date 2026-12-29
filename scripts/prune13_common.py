#!/usr/bin/env python3
"""批次 13（9l6f）：拆掉最后一批引擎界面胶水。

1. 删 MainPagerTopBar.kt（OxygenX PagerTopBar 宿主）与 MainPagerBottomTabBar.kt
   （只为横划模式把页签搬到底部），拆掉各主页面里 pagerTopBarHost != null 的分支
   ——该开关本来是 false && ...，页面一直走自己的 M3 顶栏；顺带删设置项 usePagerTopBar。
2. MainNavigationTransition：Mochi 弹簧刚度与连续圆角换成 M3 原生实现。
3. AnimatedText：Mochi 模糊交叉淡入淡出换成 fade + scale。
4. SettingItem：删掉 isCoui = false 带出的一整套 COUI 渲染分支。
5. SelectionBottomBar：删掉没用上的 COUI 工具栏 import。
"""
import os
import re
import subprocess
import sys

NL = chr(10)
ESC = chr(92)
TAB = chr(9)
DQ = chr(34)
SQ = chr(39)
APP = "app/src/main/java/io/legado/app"
U = APP + "/ui"
C = U + "/widget/components"


def read(p):
    return open(p, encoding="utf-8").read()


def write(p, s):
    open(p, "w", encoding="utf-8").write(s)


def find_brace_end(s, start):
    depth = 0
    i = start
    in_str = None
    while i < len(s):
        ch = s[i]
        if in_str:
            if ch == ESC:
                i += 2
                continue
            if ch == in_str:
                in_str = None
        elif ch == DQ or ch == SQ:
            in_str = ch
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError("unbalanced braces")


def dedent(body, n=4, strip_first=False):
    """去掉块体首尾空行，整体左移 n 个空格（保持块内相对缩进）。"""
    lines = body.split(NL)
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    out = []
    for i, l in enumerate(lines):
        if i == 0 and strip_first:
            out.append(l.lstrip())
        elif l.startswith(" " * n):
            out.append(l[n:])
        else:
            out.append(l.lstrip() if i == 0 else l)
    return NL.join(out)


def skip_ws(s, i):
    while i < len(s) and (s[i] == " " or s[i] == TAB):
        i += 1
    return i


def brace_if(text, cond, mode, prefix=None, contains=None, warn=None, tag=""):
    """处理 `[prefix]if (cond) { A } [else { B }]`。

    cond 必须以 "{" 结尾（末尾那个左花括号就是块起点）。
    mode="else"/"else_stmt" 保留 B；mode="then" 保留 A；mode="drop" 整条删。
    contains 给定时只处理体内含该字符串的匹配，其余跳过。
    """
    n = 0
    pos = 0
    plen = len(prefix) if prefix else 0
    while True:
        idx = text.find(cond, pos)
        if idx < 0:
            break
        if plen and text[max(0, idx - plen):idx] != prefix:
            pos = idx + len(cond)
            continue
        m_start = idx
        m_end = idx + len(cond)
        brace = m_end - 1
        end = find_brace_end(text, brace)
        body = text[brace + 1:end]
        if contains is not None and contains not in body:
            pos = m_end
            continue
        i = skip_ws(text, end + 1)
        if mode in ("else", "else_stmt"):
            if not text.startswith("else", i):
                if warn is not None:
                    warn.append(tag + " 没有 else 分支，按删除处理")
                ls = text.rfind(NL, 0, m_start) + 1
                if text[ls:m_start].strip() != "":
                    raise ValueError(tag + " 待删语句不在行首")
                te = text.find(NL, end)
                text = text[:ls] + text[te + 1:]
                pos = ls
                n += 1
                continue
            after = skip_ws(text, i + 4)
            if text[after] != "{":
                raise ValueError(tag + " else 后不是语句块")
            eend = find_brace_end(text, after)
            text = text[:m_start] + dedent(
                text[after + 1:eend], strip_first=True
            ) + text[eend + 1:]
            pos = m_start
        elif mode == "then":
            text = text[:m_start] + dedent(body, strip_first=True) + text[end + 1:]
            pos = m_start
        elif mode == "drop":
            ls = text.rfind(NL, 0, m_start) + 1
            if text[ls:m_start].strip() != "":
                raise ValueError(tag + " 待删语句不在行首: " + repr(text[m_start:m_start + 80]))
            te = text.find(NL, end)
            text = text[:ls] + text[te + 1:]
            pos = ls
        else:
            raise ValueError("bad mode")
        n += 1
    return text, n


def drop(src, groups, rel, warn):
    """按「连续若干行」删除，比较时忽略缩进。"""
    lines = src.split(NL)
    for g in groups:
        n = len(g)
        hit = -1
        for i in range(len(lines) - n + 1):
            if all(lines[i + j].strip() == g[j].strip() for j in range(n)):
                hit = i
                break
        if hit < 0:
            warn.append(rel + " 未找到待删行：" + g[0].strip())
            continue
        del lines[hit:hit + n]
    return NL.join(lines)


def replace_block(src, old, new, rel, warn):
    lines = src.split(NL)
    n = len(old)
    hit = -1
    for i in range(len(lines) - n + 1):
        if all(lines[i + j].strip() == old[j].strip() for j in range(n)):
            hit = i
            break
    if hit < 0:
        warn.append(rel + " 未找到替换点：" + old[0].strip())
        return src
    lines[hit:hit + n] = list(new)
    return NL.join(lines)


def insert_before(src, anchor, new, rel, warn):
    lines = src.split(NL)
    for i, l in enumerate(lines):
        if l.strip() == anchor.strip():
            lines[i:i] = list(new)
            return NL.join(lines)
    warn.append(rel + " 未找到插入点：" + anchor.strip())
    return src


def insert_after(src, anchor, new, rel, warn):
    lines = src.split(NL)
    for i, l in enumerate(lines):
        if l.strip() == anchor.strip():
            lines[i + 1:i + 1] = list(new)
            return NL.join(lines)
    warn.append(rel + " 未找到插入点：" + anchor.strip())
    return src
