package io.legado.app.ui.widget.components.mochi

import androidx.compose.foundation.focusable
import androidx.compose.ui.Modifier
import androidx.compose.ui.input.key.Key
import androidx.compose.ui.input.key.KeyEventType
import androidx.compose.ui.input.key.key
import androidx.compose.ui.input.key.onKeyEvent
import androidx.compose.ui.input.key.type

/** 键盘/遥控器上把 Enter、空格、方向键中心当作点击。 */
internal fun Modifier.keyboardClick(enabled: Boolean, onClick: () -> Unit): Modifier =
    onKeyEvent { event ->
        if (!enabled || (event.key != Key.Enter && event.key != Key.NumPadEnter &&
                event.key != Key.Spacebar && event.key != Key.DirectionCenter)) {
            false
        } else {
            if (event.type == KeyEventType.KeyUp) onClick()
            true
        }
    }.focusable(enabled)
