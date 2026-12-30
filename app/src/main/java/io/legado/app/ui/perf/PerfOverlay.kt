package io.legado.app.ui.perf

import android.os.Process
import android.os.SystemClock
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.runtime.withFrameNanos
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.core.content.edit
import io.legado.app.help.config.LocalConfig
import io.legado.app.utils.getBoolean
import io.legado.app.utils.putBoolean

/**
 * 拾阅内置性能面板：帧率 / 掉帧数 / 内存 / 冷启动耗时。
 * 隐藏入口：我的 -> 关于 -> 连点版本号 7 次；点浮层本体可关闭。
 */
object PerfOverlay {

    private const val KEY_ENABLED = "shiyuePerfOverlay"

    var enabled by mutableStateOf(LocalConfig.getBoolean(KEY_ENABLED, false))
        private set

    private var taps = 0
    private var lastTapAt = 0L

    fun toggle() {
        enabled = !enabled
        LocalConfig.edit { putBoolean(KEY_ENABLED, enabled) }
    }

    /** 连点版本号 7 次切换；超过 1.5 秒未点则重新计数。 */
    fun onVersionTap(): Boolean {
        val now = SystemClock.uptimeMillis()
        if (now - lastTapAt > 1500L) taps = 0
        lastTapAt = now
        taps++
        if (taps >= 7) {
            taps = 0
            toggle()
            return true
        }
        return false
    }
}

@Composable
fun PerfOverlayHost(modifier: Modifier = Modifier) {
    if (!PerfOverlay.enabled) return
    val coldStartMs = remember { SystemClock.uptimeMillis() - Process.getStartUptimeMillis() }
    var fps by remember { mutableIntStateOf(0) }
    var jank by remember { mutableIntStateOf(0) }
    var memMb by remember { mutableIntStateOf(0) }
    var seconds by remember { mutableIntStateOf(0) }
    var worstMs by remember { mutableIntStateOf(0) }

    LaunchedEffect(Unit) {
        var frames = 0
        var windowStart = withFrameNanos { it }
        var last = windowStart
        var windowWorstNs = 0L
        while (true) {
            val now = withFrameNanos { it }
            val deltaNs = now - last
            last = now
            frames++
            // 单帧超过 24ms 计一次掉帧（60Hz 下两帧以上）
            if (deltaNs > 24_000_000L) jank++
            if (deltaNs > windowWorstNs) windowWorstNs = deltaNs
            val span = now - windowStart
            if (span >= 1_000_000_000L) {
                fps = (frames * 1_000_000_000L / span).toInt()
                frames = 0
                windowStart = now
                worstMs = (windowWorstNs / 1_000_000L).toInt()
                windowWorstNs = 0L
                seconds++
                val rt = Runtime.getRuntime()
                memMb = ((rt.totalMemory() - rt.freeMemory()) / (1024 * 1024)).toInt()
            }
        }
    }

    Column(
        modifier = modifier
            .padding(start = 8.dp, top = 72.dp)
            .clip(RoundedCornerShape(8.dp))
            .background(Color(0xCC000000))
            .clickable { PerfOverlay.toggle() }
            .padding(horizontal = 8.dp, vertical = 6.dp),
    ) {
        Text(
            text = "FPS " + fps + "  掉帧 " + jank,
            color = Color(0xFF7CFC9A),
            fontSize = 11.sp,
            fontFamily = FontFamily.Monospace,
        )
        Text(
            text = "内存 " + memMb + "MB  冷启 " + coldStartMs + "ms",
            color = Color(0xFFEDEDED),
            fontSize = 11.sp,
            fontFamily = FontFamily.Monospace,
        )
        Text(
            text = "已测 " + seconds + "s  最长帧 " + worstMs + "ms",
            color = Color(0xFFBDBDBD),
            fontSize = 9.sp,
            fontFamily = FontFamily.Monospace,
        )
    }
}
