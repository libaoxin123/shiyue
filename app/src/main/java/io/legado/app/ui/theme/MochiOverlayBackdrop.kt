package io.legado.app.ui.theme

import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import ui.feice.mochi.effect.glass.LocalMochiBackdrop
import ui.feice.mochi.effect.glass.MochiBackdrop

/**
 * 浮层自己不开新的采样源：沿用底层已经记录好的 Mochi backdrop。
 * 打开期间固定同一个值，避免浮层重建时把自己拍进去。
 */
@Composable
internal fun rememberMochiOverlayBackdrop(visible: Boolean): MochiBackdrop? {
    val source = LocalMochiBackdrop.current
    return remember(visible) { source }
}
