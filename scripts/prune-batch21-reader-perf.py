#!/usr/bin/env python3
"""批次 21：阅读页翻页热路径减负。

1) 新增 feature/reader/ReaderCurlShadowBrushes.kt：折页阴影的渐变画笔缓存。
   折页是 60/120fps 热路径，原先一帧要新建 4 个 LinearGradient shader（每条阴影一个），
   把端点量化到整数像素后连续帧直接复用同一个 Brush。
2) ReaderCanvasSurface 的 4 处阴影绘制改走缓存（正面横/竖、纸背、书页厚度）。
3) ReaderPageCanvas 里正文图片与已缓存位图映射加 remember，避免每次重组重扫整页元素。
全部幂等：已改过就跳过。
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(".")
HELPER = ROOT / "app/src/main/java/io/legado/app/feature/reader/ReaderCurlShadowBrushes.kt"
SURFACE = ROOT / "app/src/main/java/io/legado/app/feature/reader/ReaderCanvasSurface.kt"

HELPER_KT = '''package io.legado.app.feature.reader

import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color

/**
 * 折页阴影的渐变画笔缓存。
 *
 * 折页每帧都会重算阴影边界，`Brush.horizontalGradient` / `verticalGradient` 每次调用
 * 都会新建一个 LinearGradient shader；一帧四条阴影就是四个 shader 的分配与上传。
 * 把端点量化到整数像素后缓存，连续帧里绝大多数情况直接复用同一个 Brush，
 * 端点差值小于 1px 的舍入在视觉上看不出来。
 */
internal object ReaderCurlShadowBrushes {

    private const val MAX_ENTRIES = 24

    private data class Key(
        val vertical: Boolean,
        val darkFirst: Boolean,
        val start: Int,
        val end: Int,
        val colorArgb: Int,
    )

    private val cache = HashMap<Key, Brush>(MAX_ENTRIES)

    fun horizontal(darkFirst: Boolean, left: Float, right: Float, colorArgb: Int): Brush =
        obtain(vertical = false, darkFirst = darkFirst, start = left, end = right, colorArgb = colorArgb)

    fun vertical(darkFirst: Boolean, top: Float, bottom: Float, colorArgb: Int): Brush =
        obtain(vertical = true, darkFirst = darkFirst, start = top, end = bottom, colorArgb = colorArgb)

    private fun obtain(
        vertical: Boolean,
        darkFirst: Boolean,
        start: Float,
        end: Float,
        colorArgb: Int,
    ): Brush {
        val key = Key(vertical, darkFirst, start.toInt(), end.toInt(), colorArgb)
        cache[key]?.let { return it }
        val dark = Color(colorArgb)
        val colors = if (darkFirst) listOf(dark, Color.Transparent) else listOf(Color.Transparent, dark)
        val brush = if (vertical) {
            Brush.verticalGradient(colors, key.start.toFloat(), key.end.toFloat())
        } else {
            Brush.horizontalGradient(colors, key.start.toFloat(), key.end.toFloat())
        }
        if (cache.size >= MAX_ENTRIES) cache.clear()
        cache[key] = brush
        return brush
    }
}
'''

A_H_OLD = '''                drawRect(
                    Brush.horizontalGradient(
                        if (reverse) listOf(
                            Color(ReaderCurlVisualPolicy.frontShadowDarkArgb),
                            Color.Transparent
                        ) else listOf(
                            Color.Transparent,
                            Color(ReaderCurlVisualPolicy.frontShadowDarkArgb)
                        ),
                        left,
                        right
                    ),
'''
A_H_NEW = '''                drawRect(
                    ReaderCurlShadowBrushes.horizontal(
                        darkFirst = reverse,
                        left = left,
                        right = right,
                        colorArgb = ReaderCurlVisualPolicy.frontShadowDarkArgb
                    ),
'''

A_V_OLD = '''                drawRect(
                    Brush.verticalGradient(
                        if (reverse) listOf(
                            Color(ReaderCurlVisualPolicy.frontShadowDarkArgb),
                            Color.Transparent
                        ) else listOf(
                            Color.Transparent,
                            Color(ReaderCurlVisualPolicy.frontShadowDarkArgb)
                        ),
                        top,
                        bottom
                    ), Offset(left, top), Size(right - left, bottom - top)
'''
A_V_NEW = '''                drawRect(
                    ReaderCurlShadowBrushes.vertical(
                        darkFirst = reverse,
                        top = top,
                        bottom = bottom,
                        colorArgb = ReaderCurlVisualPolicy.frontShadowDarkArgb
                    ), Offset(left, top), Size(right - left, bottom - top)
'''

BACK_OLD = "Brush.horizontalGradient(if (reverse) listOf(Color(ReaderCurlVisualPolicy.backShadowDarkArgb), Color.Transparent) else listOf(Color.Transparent, Color(ReaderCurlVisualPolicy.backShadowDarkArgb)), left, right)"
BACK_NEW = "ReaderCurlShadowBrushes.horizontal(reverse, left, right, ReaderCurlVisualPolicy.backShadowDarkArgb)"

FOLDER_OLD = "Brush.horizontalGradient(if (reverse) listOf(Color.Transparent, Color(ReaderCurlVisualPolicy.folderShadowDarkArgb)) else listOf(Color(ReaderCurlVisualPolicy.folderShadowDarkArgb), Color.Transparent), left, right)"
FOLDER_NEW = "ReaderCurlShadowBrushes.horizontal(!reverse, left, right, ReaderCurlVisualPolicy.folderShadowDarkArgb)"

IMAGES_OLD = '''    val pageImages = page.elements.filterIsInstance<ReaderElement.Image>()
    val cachedImages = pageImages.mapNotNull { element ->
        cachedImage(element)?.takeUnless(Bitmap::isRecycled)?.let { element to it }
    }.toMap()
'''
IMAGES_NEW = '''    val pageImages = remember(page.elements) {
        page.elements.filterIsInstance<ReaderElement.Image>()
    }
    val cachedImages = remember(page.elements) {
        pageImages.mapNotNull { element ->
            cachedImage(element)?.takeUnless(Bitmap::isRecycled)?.let { element to it }
        }.toMap()
    }
'''


def read(p: pathlib.Path) -> str:
    return p.read_text(encoding="utf-8") if p.is_file() else ""


def run() -> int:
    changed = []
    skipped = []

    HELPER.parent.mkdir(parents=True, exist_ok=True)
    if read(HELPER) != HELPER_KT:
        HELPER.write_text(HELPER_KT, encoding="utf-8")
        changed.append(str(HELPER))

    src = read(SURFACE)
    if not src:
        print("PRUNE_WARN 21: ReaderCanvasSurface.kt 不存在")
    else:
        out = src
        for old, new, name in (
            (A_H_OLD, A_H_NEW, "正面横向阴影"),
            (A_V_OLD, A_V_NEW, "正面竖向阴影"),
            (BACK_OLD, BACK_NEW, "纸背阴影"),
            (FOLDER_OLD, FOLDER_NEW, "书页厚度阴影"),
            (IMAGES_OLD, IMAGES_NEW, "正文图片记住"),
        ):
            if new.strip().splitlines()[0] in out or (old not in out and name != "正文图片记住"):
                if old not in out:
                    skipped.append(name + "：已改或不匹配")
                continue
            if old in out:
                out = out.replace(old, new, 1)
            else:
                skipped.append(name + "：找不到锚点")
        if out != src:
            SURFACE.write_text(out, encoding="utf-8")
            changed.append(str(SURFACE))

    for s in skipped:
        print("PRUNE_WARN 21: " + s)

    if not changed:
        print("PRUNE_SAME 21: 折页阴影缓存与图片记住已就位")
        return 0

    for c in changed:
        print("PRUNE_21: 写入 " + c)

    subprocess.run(["git", "add", "-A"], check=True)
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
    subprocess.run(
        ["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"],
        check=True,
    )
    subprocess.run(["git", "commit", "-m", "perf(reader): 折页阴影画笔缓存 + 正文图片映射 remember（批次 21）"], check=True)
    subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
    subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
    return 0


if __name__ == "__main__":
    sys.exit(run())
