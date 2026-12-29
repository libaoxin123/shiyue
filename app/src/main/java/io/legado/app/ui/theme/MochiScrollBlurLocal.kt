package io.legado.app.ui.theme

import androidx.compose.runtime.MutableState
import androidx.compose.runtime.compositionLocalOf

/** 滚动模糊进度：只有 Mochi 引擎会写入，Material 下恒为 null。 */
internal val LocalMochiScrollBlurProgress = compositionLocalOf<MutableState<() -> Float>?> { null }
