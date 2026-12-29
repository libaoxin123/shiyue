#!/usr/bin/env python3
"""批次 9l4e：AppScaffold 去引擎化（COUI 顶栏宿主 / Miuix 玻璃 / Mochi 材质）。

AppScaffold 是引擎分支最密的文件：12 处守卫（`false &&`、`if (false)`）分散在
变量声明、CompositionLocalProvider、Bar 槽位与正文采样源的 Modifier 链里。
这里全部按「已知片段整段替换」处理，最后清掉确实无人引用的引擎 import。
"""
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
TARGET = APP + "/ui/widget/components/AppScaffold.kt"

ENGINE_KEYWORDS = ("Miuix", "miuix", "Coui", "coui", "Mochi", "mochi", "Oxygen", "oxygen")
EXTRA_NAMES = ("ThemeResolver", "AppGlassOverlayState")

PAIRS = [
    (
        """    contentColor: Color = if (false) io.oxygenx.theme.OxygenTheme.colorScheme.onSurface
        else contentColorFor(MiuixTheme.colorScheme.surface),""",
        "    contentColor: Color = contentColorFor(LegadoTheme.colorScheme.surface),",
    ),
    (
        """     * COUI 的玻璃材质会把采样源图层画进自己的 patch；浮层若位于采样源子树内，源图层就成了
     * 自己的子节点，hwui 在 `prepareTree` 阶段无限递归，直到 RenderThread 栈溢出（native 闪退）。
     * 浮层通过 [LocalCouiPageBackdrop] 取得正文采样源，因此必须画在这个槽位里。""",
        "     * 浮层与正文采样源是兄弟节点，避免材质采样把浮层自己画进源图层。",
    ),
    (
        """    // COUI 的顶栏材质是外观的一部分，不再受 enableBlur 控制。
    val couiBackdrop = if (false && ThemeResolver.isCouiSupported() &&
        nativeSamplingSupported && topBar != null
    ) {
        rememberCouiBackdrop {
            drawRect(backdropBaseColor)
            drawContent()
        }
    } else null
    val couiTopBarHost = if (false && topBar != null) {
        val view = LocalView.current
        remember(couiBackdrop, view) { AppCouiTopBarHost(couiBackdrop, view) }
    } else null
""",
        "",
    ),
    (
        """    val miuixEngine = false
    val miuixSurfaceColor = MiuixTheme.colorScheme.surface
    val miuixBarBlur = miuixEngine && nativeSamplingSupported && hasBars
    val miuixGlassMenus = miuixEngine && themeSettings.useHyperOs4Components &&
        ThemeResolver.isBlurSupported()
    val miuixBackdrop = if (nativeSamplingSupported && (miuixBarBlur || miuixGlassMenus)) {
        // The scaffold surface sits outside this recording. Match its visible base color.
        rememberMiuixLayerBackdrop(backgroundColor = miuixSurfaceColor)
    } else null
""",
        "",
    ),
    (
        """    val mochiTopBarGlassEnabled = false &&
        nativeSamplingSupported && topBar != null && themeSettings.mochiTopBarLiquidGlass
    val mochiScrollBlur = false &&
        nativeSamplingSupported && topBar != null && themeSettings.mochiScrollEdgeBlurEnabled
    val mochiScrollProgress = if (mochiScrollBlur) remember { mutableStateOf<() -> Float>({ 1f }) } else null
    val mochiBackdrop = if (mochiTopBarGlassEnabled) {
        rememberMochiBackdrop(backdropBaseColor)
    } else null
    val mochiRegistry = LocalMochiBackdropRegistry.current
    val mochiOwner = remember { Any() }
    if (false) {
        DisposableEffect(mochiRegistry, mochiBackdrop) {
            mochiRegistry?.register(mochiOwner, mochiBackdrop)
            onDispose { mochiRegistry?.unregister(mochiOwner) }
        }
    }
""",
        "",
    ),
    (
        """    val contentDrawsBehindBars =
        alwaysDrawBehindBars || hazeState != null || miuixBarBlur || mochiBackdrop != null ||
            mochiScrollBlur || couiBackdrop != null""",
        "    val contentDrawsBehindBars = alwaysDrawBehindBars || hazeState != null",
    ),
    (
        """    val miuixContainerColor = if (hasImageBg && miuixBackdrop == null) {
        Color.Transparent
    } else {
        miuixSurfaceColor
    }
""",
        "",
    ),
    (
        """    val parentGlassOverlay = LocalAppGlassOverlay.current
    val glassOverlay = if (miuixGlassMenus) parentGlassOverlay ?: remember { AppGlassOverlayState() } else null
    if (miuixGlassMenus && parentGlassOverlay != null) {
        val owner = remember { Any() }
        // Publish the same recording used by the bars. A null source also masks older pages.
        SideEffect { parentGlassOverlay.registerBackdrop(owner, miuixBackdrop) }
        DisposableEffect(parentGlassOverlay, owner) {
            onDispose { parentGlassOverlay.unregisterBackdrop(owner) }
        }
    }
""",
        "",
    ),
    (
        """        LocalMiuixBarBackdrop provides miuixBackdrop,
        LocalHasMiuixPopupHost provides (false),
        LocalMochiBackdrop provides mochiBackdrop,
        LocalMochiScrollBlurProgress provides mochiScrollProgress,
        LocalAppGlassOverlay provides glassOverlay,
        LocalScaffoldBackgroundColor provides when {
            hasImageBg -> Color.Unspecified
            miuixEngine -> miuixContainerColor
            else -> containerColor
        },""",
        """        LocalScaffoldBackgroundColor provides if (hasImageBg) Color.Unspecified else containerColor,""",
    ),
    (
        """                    if (topBar != null) {
                        if (false) {
                            val materials = MochiTheme.materials.let {
                                if (mochiScrollBlur) it else it.copy(scrollEdge = null)
                            }
                            val barMaterials = if (mochiTopBarGlassEnabled) {
                                materials.copy(control = MochiGlassDefaults.Regular)
                            } else {
                                materials.copy(bar = null, control = null)
                            }
                            MochiMaterialsScope(barMaterials) { topBar() }
                        } else if (false) {
                            CompositionLocalProvider(LocalAppCouiTopBarHost provides couiTopBarHost) { topBar() }
                        } else {
                            topBar()
                        }
                    }""",
        """                    if (topBar != null) {
                        topBar()
                    }""",
    ),
    (
        """                    // 只向独立栏位提供页面源，正文里的 FAB 不得采样自身。
                    CompositionLocalProvider(LocalCouiPageBackdrop provides couiBackdrop) {
                        floatingActionButton()
                    }""",
        "                    floatingActionButton()",
    ),
    (
        """                val scaffoldPadding = couiTopBarHost?.scrollBehavior?.state
                    ?.contentPadding(paddingValues, density) ?: paddingValues""",
        "                val scaffoldPadding = paddingValues",
    ),
    (
        """                            .then(if (couiBackdrop != null) Modifier.couiBackdrop(couiBackdrop) else Modifier)
                            .mochiBackdropSource(mochiBackdrop)
                            .then(
                                if (mochiScrollProgress != null && scaffoldPadding.calculateTopPadding() > 0.dp) {
                                    Modifier.mochiScrollEdgeBlur(scaffoldPadding.calculateTopPadding()) { mochiScrollProgress.value() }
                                } else Modifier
                            )
""",
        "",
    ),
    (
        """                    // 页面级浮层画在正文采样源之外。COUI 的玻璃材质会把正文图层画进自己的
                    // patch；浮层若留在采样源子树里，该图层就成为自己的子节点，hwui 的
                    // prepareTree 会无限递归直到 RenderThread 栈溢出（native 闪退）。
                    CompositionLocalProvider(LocalCouiPageBackdrop provides couiBackdrop) {
                        Box(modifier = Modifier.fillMaxSize(), content = overlay)
                    }""",
        """                    // 页面级浮层画在正文采样源之外，与源图层是兄弟节点。
                    Box(modifier = Modifier.fillMaxSize(), content = overlay)""",
    ),
]

UNWRAPS = [
    ("            if (mochiBackdrop == null && !mochiScrollBlur && couiBackdrop == null) {", ") {"),
    (
        "                        if (mochiBackdrop != null || mochiScrollBlur || couiBackdrop != null) {",
        ") {",
    ),
]


def skip_string(text, i):
    j = i + 1
    while j < len(text):
        if text[j] == "\\":
            j += 2
            continue
        if text[j] == '"':
            return j + 1
        j += 1
    return j


def match_brace(text, i):
    depth = 0
    j = i
    while j < len(text):
        c = text[j]
        if c == '"':
            j = skip_string(text, j)
            continue
        if text.startswith("//", j):
            k = text.find("\n", j)
            j = len(text) if k < 0 else k
            continue
        if c == "{" and depth >= 0:
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


def dedent(body, step=4):
    out = []
    for line in body.split("\n"):
        if line.startswith(" " * step):
            line = line[step:]
        out.append(line if line.strip() else "")
    return "\n".join(out)


def unwrap(text, start, open_tok, warn):
    if text.count(start) != 1:
        warn.append(f"UNWRAP 起点 {text.count(start)} 处：{start[:44]}")
        return text
    i = text.find(start)
    if start.rstrip().endswith("{"):
        brace = i + start.rindex("{")
    else:
        k = text.find(open_tok, i + len(start))
        brace = text.find("{", k) if k >= 0 else -1
    if brace < 0:
        warn.append(f"UNWRAP 无大括号：{start[:44]}")
        return text
    close = match_brace(text, brace)
    if close < 0:
        warn.append(f"UNWRAP 括号不配对：{start[:44]}")
        return text
    return text[:i] + dedent(text[brace + 1:close]) + text[close + 1:]


def used_as_identifier(name, body):
    i = body.find(name)
    while i >= 0:
        before = body[i - 1] if i else " "
        tail = i + len(name)
        after = body[tail] if tail < len(body) else " "
        if not (before.isalnum() or before == "_") and not (after.isalnum() or after == "_"):
            return True
        i = body.find(name, i + 1)
    return False


def drop_unused_engine_imports(text):
    lines = text.split("\n")
    removed = 0
    for idx, line in enumerate(list(lines)):
        if not line.startswith("import "):
            continue
        decl = line[len("import "):].strip()
        name = decl.split(" as ")[-1].strip() if " as " in decl else decl.rsplit(".", 1)[-1]
        if not (any(k in name for k in ENGINE_KEYWORDS) or name in EXTRA_NAMES):
            continue
        body = "\n".join(l for l in lines if l is not None and l != line)
        if used_as_identifier(name, body):
            continue
        lines[idx] = None
        removed += 1
    return "\n".join(l for l in lines if l is not None), removed


def balance(text):
    braces = parens = 0
    i = 0
    while i < len(text):
        c = text[i]
        if text.startswith("//", i):
            k = text.find("\n", i)
            i = len(text) if k < 0 else k
            continue
        if c == '"':
            i += 1
            while i < len(text):
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == '"':
                    break
                i += 1
            i += 1
            continue
        if c == "{":
            braces += 1
        elif c == "}":
            braces -= 1
        elif c == "(":
            parens += 1
        elif c == ")":
            parens -= 1
        i += 1
    return (braces, parens)


def main() -> int:
    before = open(TARGET, encoding="utf-8").read()
    if "val miuixEngine = false" not in before and "couiTopBarHost" not in before:
        print("PRUNE_SAME 9l4e: AppScaffold 已只剩 M3")
        return 0
    warn = []
    text = before
    for old, new in PAIRS:
        if old in text:
            text = text.replace(old, new, 1)
        else:
            warn.append(f"替换缺失：{old.strip().splitlines()[0][:44]}")
    for start, open_tok in UNWRAPS:
        text = unwrap(text, start, open_tok, warn)
    while "\n\n\n" in text:
        text = text.replace("\n\n\n", "\n\n")
    text, n = drop_unused_engine_imports(text)
    for w in warn:
        print(f"PRUNE_WARN 9l4e: {w}")
    if balance(text) != balance(before):
        print("PRUNE_WARN 9l4e: 括号增量不一致，跳过")
        return 1
    for k in ("miuixEngine", "mochiBackdrop", "mochiScroll", "couiBackdrop", "couiTopBarHost",
              "glassOverlay", "LocalCouiPageBackdrop", "MiuixTheme", "MochiTheme"):
        if k in text:
            print(f"PRUNE_WARN 9l4e: 仍有残留 {k}，跳过")
            return 1
    open(TARGET, "w", encoding="utf-8").write(text)
    print(f"PRUNE_9L4E: AppScaffold {len(before.splitlines())} -> {len(text.splitlines())} 行（import -{n}）")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l4e): AppScaffold 只留 M3 采样源"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
