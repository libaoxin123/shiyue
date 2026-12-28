package io.legado.app.ui.theme

/**
 * 拾阅：只保留 Material 3 Expressive 一套组件实现。
 *
 * 上游这里是 material / miuix / mochi / coui / oxygen 五选一的运行时开关；拾阅把候选收敛成
 * 单值，`when` 分支与比较全部只是兼容写法，不再有第二套 UI 的可能。
 */
enum class ComposeEngine {
    Material,
}
