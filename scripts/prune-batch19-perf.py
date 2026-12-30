#!/usr/bin/env python3
"""批次 19：内置性能面板 + 冷启动维护任务延后。

1) 新增 ui/perf/PerfOverlay.kt：帧率 / 掉帧 / 内存 / 冷启动耗时浮层，
   隐藏入口在「关于」页连点版本号 7 次。
2) MainActivity 根布局叠上该浮层（zIndex 100）。
3) AboutScreen 的版本号卡片加 onClick。
4) App.kt 把启动即跑的数据库清理 / 缓存清理 / 简繁预加载 / 阅读进度同步
   往后推 1.5 秒，保证首帧不被后台维护抢 IO。
全部幂等：已改过就跳过。
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(".")
PERF_FILE = ROOT / "app/src/main/java/io/legado/app/ui/perf/PerfOverlay.kt"
MAIN = ROOT / "app/src/main/java/io/legado/app/ui/main/MainActivity.kt"
ABOUT = ROOT / "app/src/main/java/io/legado/app/ui/about/AboutScreen.kt"
APP = ROOT / "app/src/main/java/io/legado/app/App.kt"

PERF_KT = '''package io.legado.app.ui.perf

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

    LaunchedEffect(Unit) {
        var frames = 0
        var windowStart = withFrameNanos { it }
        var last = windowStart
        while (true) {
            val now = withFrameNanos { it }
            val deltaNs = now - last
            last = now
            frames++
            // 单帧超过 24ms 计一次掉帧（60Hz 下两帧以上）
            if (deltaNs > 24_000_000L) jank++
            val span = now - windowStart
            if (span >= 1_000_000_000L) {
                fps = (frames * 1_000_000_000L / span).toInt()
                frames = 0
                windowStart = now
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
            text = "已测 " + seconds + "s  点此关闭",
            color = Color(0xFFBDBDBD),
            fontSize = 9.sp,
            fontFamily = FontFamily.Monospace,
        )
    }
}
'''

PERF_IMPORT = "import io.legado.app.ui.perf.PerfOverlayHost\n"
PERF_IMPORT_TOGGLE = "import io.legado.app.ui.perf.PerfOverlay\n"

MAIN_ANCHOR = """            PrivateAppStartGate {
                Box(modifier = Modifier.fillMaxSize()) {
"""
MAIN_PATCH = MAIN_ANCHOR + """                    PerfOverlayHost(
                        Modifier
                            .align(Alignment.TopStart)
                            .zIndex(100f)
                    )
"""

ABOUT_ANCHOR = """            TextCard(
                text = versionName,
"""
ABOUT_PATCH = """            TextCard(
                text = versionName,
                onClick = { PerfOverlay.onVersionTap() },
"""

APP_ANCHOR = "            //清除过期数据\n"
APP_PATCH = "            // 首帧之后再跑数据库清理、缓存清理、简繁预加载、进度同步，避免与界面争 IO\n            delay(1500)\n            //清除过期数据\n"


def read(p: pathlib.Path) -> str:
    return p.read_text(encoding="utf-8") if p.is_file() else ""


def run() -> int:
    changed = []
    skipped = []

    # 1) 性能面板源文件
    PERF_FILE.parent.mkdir(parents=True, exist_ok=True)
    if read(PERF_FILE) != PERF_KT:
        PERF_FILE.write_text(PERF_KT, encoding="utf-8")
        changed.append(str(PERF_FILE))

    # 2) MainActivity：import + 浮层
    src = read(MAIN)
    if src:
        out = src
        if "PerfOverlayHost(" not in out and MAIN_ANCHOR in out:
            out = out.replace(MAIN_ANCHOR, MAIN_PATCH, 1)
        if "import io.legado.app.ui.perf.PerfOverlayHost" not in out:
            out = out.replace("import androidx.compose.ui.Modifier\n",
                              "import androidx.compose.ui.Modifier\n" + PERF_IMPORT, 1)
        if "import androidx.compose.ui.zIndex" not in out:
            out = out.replace("import androidx.compose.ui.Modifier\n",
                              "import androidx.compose.ui.Modifier\n" + "import androidx.compose.ui.zIndex\n", 1)
        if "import androidx.compose.ui.Alignment" not in out:
            out = out.replace("import androidx.compose.ui.Modifier\n",
                              "import androidx.compose.ui.Modifier\n" + "import androidx.compose.ui.Alignment\n", 1)
        if out != src:
            MAIN.write_text(out, encoding="utf-8")
            changed.append(str(MAIN))
        elif "PerfOverlayHost(" not in out:
            skipped.append("MainActivity 锚点未命中")
    else:
        skipped.append("MainActivity 不存在")

    # 3) AboutScreen：版本号可点
    src = read(ABOUT)
    if src:
        out = src
        if "PerfOverlay.onVersionTap" not in out and ABOUT_ANCHOR in out:
            out = out.replace(ABOUT_ANCHOR, ABOUT_PATCH, 1)
        if "import io.legado.app.ui.perf.PerfOverlay" not in out:
            out = out.replace("import io.legado.app.R\n",
                              "import io.legado.app.R\n" + PERF_IMPORT_TOGGLE, 1)
        if out != src:
            ABOUT.write_text(out, encoding="utf-8")
            changed.append(str(ABOUT))
        elif "PerfOverlay.onVersionTap" not in out:
            skipped.append("AboutScreen 锚点未命中")
    else:
        skipped.append("AboutScreen 不存在")

    # 4) App.kt：维护任务延后
    src = read(APP)
    if src:
        out = src
        if "delay(1500)" not in out and APP_ANCHOR in out:
            out = out.replace(APP_ANCHOR, APP_PATCH, 1)
            if "import kotlinx.coroutines.delay" not in out:
                out = out.replace("import kotlinx.coroutines.Dispatchers.Main\n",
                                  "import kotlinx.coroutines.Dispatchers.Main\n" + "import kotlinx.coroutines.delay\n", 1)
        if out != src:
            APP.write_text(out, encoding="utf-8")
            changed.append(str(APP))
        elif "delay(1500)" not in out:
            skipped.append("App.kt 锚点未命中")
    else:
        skipped.append("App.kt 不存在")

    for s in skipped:
        print("PRUNE_WARN 19: " + s)

    if not changed:
        print("PRUNE_SAME 19: 性能面板与启动延后已存在")
        return 0

    for c in changed:
        print("PRUNE_19: 写入 " + c)

    subprocess.run(["git", "add", "-A"], check=True)
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
    subprocess.run(
        ["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"],
        check=True,
    )
    subprocess.run(["git", "commit", "-m", "feat(perf): 内置性能面板 + 冷启动维护任务延后（批次 19）"], check=True)
    subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
    subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
    return 0


if __name__ == "__main__":
    sys.exit(run())
