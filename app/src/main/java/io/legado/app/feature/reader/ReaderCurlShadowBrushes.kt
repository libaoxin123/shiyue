package io.legado.app.feature.reader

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
