package io.legado.app.ui.theme

import androidx.compose.runtime.compositionLocalOf
import top.yukonga.miuix.kmp.blur.LayerBackdrop

/** 顶栏/底栏玻璃采样的 backdrop；当前只由玻璃菜单宿主读取。 */
internal val LocalMiuixBarBackdrop = compositionLocalOf<LayerBackdrop?> { null }
