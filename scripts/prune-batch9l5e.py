#!/usr/bin/env python3
"""批次 9l5e：ColorPickerSheet 用自绘 M3 色板替掉 miuix ColorPalette。

取色面板是最后一个还依赖引擎组件的弹层。库的 `ColorPalette(rows = 8, hueColumns = 12)`
在这里只当「12 列色相 × 8 行明度的点选网格」用，没有用到预览与拖拽；换成本文件内的
`M3ColorPalette`（圆角色块 + 选中描边 + M3 水波纹）即可完全等价，还能顺手删掉
`ColorPicker` / `ColorSpace` 两个导入。取色值仍走 HSV，十六进制输入与保存逻辑不动。
"""
import subprocess
import sys

APP = "app/src/main/java/io/legado/app"
TARGET = APP + "/ui/widget/components/dialog/ColorPickerSheet.kt"

DROP_IMPORTS = (
    "import top.yukonga.miuix.kmp.basic.ColorPalette\n",
    "import top.yukonga.miuix.kmp.basic.ColorPicker\n",
    "import top.yukonga.miuix.kmp.basic.ColorSpace\n",
)

ADD_IMPORTS = (
    "import androidx.compose.foundation.clickable\n",
    "import androidx.compose.foundation.layout.Arrangement\n",
    "import androidx.compose.foundation.layout.aspectRatio\n",
)

OLD_CALL = """            ColorPalette(
                color = currentColor,
                onColorChanged = { color ->
                    currentColor = color
                    hexInput = color.toArgb().asHexColorString()
                    isHexInputError = false
                },
                rows = 8,
                hueColumns = 12,
                modifier = Modifier.fillMaxWidth(),
                showPreview = false
            )"""

NEW_CALL = """            M3ColorPalette(
                color = currentColor,
                onColorChanged = { color ->
                    currentColor = color
                    hexInput = color.toArgb().asHexColorString()
                    isHexInputError = false
                },
                modifier = Modifier.fillMaxWidth()
            )"""

PALETTE = """
/**
 * 12 列色相 × 8 行明度的点选色板。
 *
 * 行从上到下由亮到暗（明度 1.0 → 0.3），列即色相环均分；点选回调给到精确的 [Color]，
 * 选中项以主色描边标记。整块用圆角色块排布，与设置页的卡片圆角一致。
 */
@Composable
private fun M3ColorPalette(
    color: Color,
    onColorChanged: (Color) -> Unit,
    modifier: Modifier = Modifier,
    rows: Int = 8,
    hueColumns: Int = 12,
) {
    val selectedArgb = color.toArgb()
    Column(modifier, verticalArrangement = Arrangement.spacedBy(6.dp)) {
        for (row in 0 until rows) {
            val value = 1f - row * (0.7f / (rows - 1).coerceAtLeast(1))
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(6.dp),
            ) {
                for (column in 0 until hueColumns) {
                    val hue = column * 360f / hueColumns
                    val swatch = Color.hsv(hue, 0.82f, value)
                    val selected = swatch.toArgb() == selectedArgb
                    val shape = RoundedCornerShape(8.dp)
                    Spacer(
                        modifier = Modifier
                            .weight(1f)
                            .aspectRatio(1f)
                            .clip(shape)
                            .background(swatch)
                            .border(
                                width = if (selected) 2.dp else 1.dp,
                                color = if (selected) LegadoTheme.colorScheme.primary
                                else LegadoTheme.colorScheme.outlineVariant,
                                shape = shape,
                            )
                            .clickable { onColorChanged(swatch) }
                    )
                }
            }
        }
    }
}
"""


def main() -> int:
    before = open(TARGET, encoding="utf-8").read()
    if "M3ColorPalette(" in before:
        print("PRUNE_SAME 9l5e: ColorPickerSheet 已用自绘色板")
        return 0
    warn = []
    text = before
    if OLD_CALL in text:
        text = text.replace(OLD_CALL, NEW_CALL, 1)
    else:
        print("PRUNE_WARN 9l5e: 未找到 ColorPalette 调用，跳过")
        return 1
    for line in DROP_IMPORTS:
        text = text.replace(line, "")
    anchor = "import androidx.compose.foundation.background\n"
    if anchor in text:
        missing = "".join(l for l in ADD_IMPORTS if l not in text)
        text = text.replace(anchor, anchor + missing, 1)
    else:
        warn.append("未找到 import 锚点，缺少的 androidx import 未补")
    text = text.rstrip("\n") + "\n" + PALETTE
    for w in warn:
        print(f"PRUNE_WARN 9l5e: {w}")
    for k in ("ColorSpace", "top.yukonga.miuix", "Miuix"):
        if k in text:
            print(f"PRUNE_WARN 9l5e: 仍有残留 {k}，跳过")
            return 1
    if text.count("{") - text.count("}") != before.count("{") - before.count("}"):
        print("PRUNE_WARN 9l5e: 大括号增量不一致，跳过")
        return 1
    open(TARGET, "w", encoding="utf-8").write(text)
    print(f"PRUNE_9L5E: ColorPickerSheet {len(before.splitlines())} -> {len(text.splitlines())} 行")
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["git", "commit", "-m", "prune(batch9l5e): ColorPickerSheet 自绘 M3 色板"])
    subprocess.run(["git", "pull", "--rebase"])
    subprocess.run(["git", "push"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
