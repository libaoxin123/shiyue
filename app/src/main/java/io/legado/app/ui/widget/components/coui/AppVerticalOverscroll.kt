package io.legado.app.ui.widget.components.coui

import androidx.compose.foundation.OverscrollEffect
import androidx.compose.foundation.ScrollState
import androidx.compose.foundation.rememberOverscrollEffect
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier

@Composable
internal fun rememberAppVerticalOverscrollEffect(): OverscrollEffect? = rememberOverscrollEffect()

@Composable
internal fun Modifier.appVerticalScroll(state: ScrollState, enabled: Boolean = true): Modifier =
    verticalScroll(state, enabled = enabled)
