#!/usr/bin/env python3
"""批次 20：阅读统计增强（本周/本月/日均/连续天数）+ 文件名智能解析书名作者。

1) 新增 model/localBook/ShiyueFileNameParser.kt：清理下载站/完结标签/序号，
   再按《书名》作者、作者：、[作者]书名、书名 by 作者、书名（作者）、书名_作者 拆出书名与作者。
2) LocalBook.analyzeNameAuthor：历史正则都没命中时，先用上面的智能解析兜底。
3) ReadRecordOverviewScreen：统计卡再多出本周、本月、日均、连续阅读四项。
4) 两份 strings.xml 补四个标签文案。
全部幂等：已改过就跳过。
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(".")
PARSER = ROOT / "app/src/main/java/io/legado/app/model/localBook/ShiyueFileNameParser.kt"
LOCALBOOK = ROOT / "app/src/main/java/io/legado/app/model/localBook/LocalBook.kt"
SCREEN = ROOT / "app/src/main/java/io/legado/app/ui/book/readRecord/ReadRecordOverviewScreen.kt"
STR_EN = ROOT / "app/src/main/res/values/strings.xml"
STR_ZH = ROOT / "app/src/main/res/values-zh-rCN/strings.xml"

PARSER_KT = '''package io.legado.app.model.localBook

/**
 * 从文件名猜书名与作者：只在历史正则规则都没命中时作为兜底，因此不会改变
 * 已经能正确识别的「作者 - 书名」类文件。
 */
private val SHIYUE_TAG_BLOCK = Regex("""[【\[（(][^】\]）)]{0,14}[】\]）)]""")
private val SHIYUE_TAG_WORDS = Regex(
    """完结|全本|完本|精校|校对|连载中?|出版|下载|无删|福利|最新章节|TXT|EPUB|VIP|www\.|\.com|\.net|\.org|小说网|书屋|书城|电子书""",
    RegexOption.IGNORE_CASE,
)
private val SHIYUE_LEAD_INDEX = Regex("""^\s*[（(\[]?\s*\d{1,4}\s*[）)\]]?\s*[.、)_\-]\s*""")
private val SHIYUE_TAIL_SITE = Regex(
    """(?i)[\-_—\s]*(www\.[\w.\-]+|[\u4e00-\u9fa5]{2,8}(小说网|书屋|书城|电子书下载))$"""
)
private val SHIYUE_SPACES = Regex("""\s{2,}""")
private val SHIYUE_VOLUME = Regex("""^第?[0-9一二三四五六七八九十百千]{1,5}[卷册部]$|^(?i:v|vol\.?)\s?\d{1,3}$""")

internal fun shiyueCleanFileName(raw: String): String {
    var s = raw.trim()
    s = SHIYUE_LEAD_INDEX.replace(s, "")
    s = SHIYUE_TAG_BLOCK.replace(s) { m -> if (SHIYUE_TAG_WORDS.containsMatchIn(m.value)) "" else m.value }
    s = SHIYUE_TAIL_SITE.replace(s, "")
    s = SHIYUE_SPACES.replace(s, " ")
    return s.trim(' ', '-', '_', '.', '、', '·').ifBlank { raw.trim() }
}

internal fun shiyueSmartNameAuthor(text: String): Pair<String, String>? {
    val s = text.trim()
    if (s.isEmpty()) return null

    fun valid(name: String, author: String): Boolean {
        if (name.length !in 1..60 || author.length !in 1..24) return false
        if (name == author) return false
        if (SHIYUE_TAG_WORDS.containsMatchIn(author)) return false
        // 全数字/纯卷号不会被当成作者，避开《书名》(3)、书名_2 这类误拆
        if (author.none { it.isLetter() }) return false
        if (SHIYUE_VOLUME.containsMatchIn(author)) return false
        return true
    }

    fun pair(name: String, author: String): Pair<String, String>? {
        val n = name.trim().trim('《', '》', ' ', '_', '-', '·', '.', '、')
        val a = author.trim().trim('《', '》', ' ', '_', '-', '·', '.', '、')
        return if (valid(n, a)) n to a else null
    }

    Regex("""^《(.+?)》\s*(?:作者[:：]\s*)?(.+)$""").find(s)?.let { m ->
        pair(m.groupValues[1], m.groupValues[2])?.let { return it }
    }
    Regex("""^(.{1,40}?)\s*作者[:：]\s*(.{1,20})$""").find(s)?.let { m ->
        pair(m.groupValues[1], m.groupValues[2])?.let { return it }
    }
    Regex("""^\[(.{1,20})]\s*(.{1,40})$""").find(s)?.let { m ->
        pair(m.groupValues[2], m.groupValues[1])?.let { return it }
    }
    Regex("""^(.{1,40}?)\s+by\s+(.{1,20})$""", RegexOption.IGNORE_CASE).find(s)?.let { m ->
        pair(m.groupValues[1], m.groupValues[2])?.let { return it }
    }
    Regex("""^(.{1,40}?)[（(]([^）)]{1,20})[）)]$""").find(s)?.let { m ->
        pair(m.groupValues[1], m.groupValues[2])?.let { return it }
    }
    Regex("""^(.{1,40}?)[_＿|｜](.{1,20})$""").find(s)?.let { m ->
        pair(m.groupValues[1], m.groupValues[2])?.let { return it }
    }
    return null
}
'''

LOCALBOOK_ANCHOR = """            name = BookHelp.formatBookName(tempFileName)
            author = BookHelp.formatBookAuthor(tempFileName.replace(name, ""))
"""
LOCALBOOK_PATCH = """            // 历史正则都没命中时，用智能文件名解析兜底
            shiyueSmartNameAuthor(shiyueCleanFileName(tempFileName))?.let { return it }
            name = BookHelp.formatBookName(tempFileName)
            author = BookHelp.formatBookAuthor(tempFileName.replace(name, ""))
"""

SCREEN_ANCHOR = "                StatsGridCard(title = stringResource(R.string.reading_data), items = stats)\n"
SCREEN_PATCH = """                val today = LocalDate.now()
                val weekStart = today.with(java.time.DayOfWeek.MONDAY)
                val monthStart = today.withDayOfMonth(1)
                val readTimes = state.allReadTimes
                val weekMs = readTimes.filterKeys { !it.isBefore(weekStart) && !it.isAfter(today) }.values.sum()
                val monthMs = readTimes.filterKeys { !it.isBefore(monthStart) && !it.isAfter(today) }.values.sum()
                val avgMs = if (state.readingDays > 0) state.totalTime / state.readingDays else 0L
                var streakDays = 0
                var cursor = if ((readTimes[today] ?: 0L) > 0L) today else today.minusDays(1)
                while ((readTimes[cursor] ?: 0L) > 0L) {
                    streakDays++
                    cursor = cursor.minusDays(1)
                }
                StatsGridCard(
                    title = stringResource(R.string.reading_data),
                    items = stats + listOf(
                        StatItem(stringResource(R.string.shiyue_week_read), ReadRecordFormatter.formatDuration(weekMs)),
                        StatItem(stringResource(R.string.shiyue_month_read), ReadRecordFormatter.formatDuration(monthMs)),
                        StatItem(stringResource(R.string.shiyue_daily_avg), ReadRecordFormatter.formatDuration(avgMs)),
                        StatItem(stringResource(R.string.shiyue_streak), stringResource(R.string.days_format, streakDays)),
                    )
                )
"""

ZH_ADD = """    <string name="shiyue_week_read">本周</string>
    <string name="shiyue_month_read">本月</string>
    <string name="shiyue_daily_avg">日均</string>
    <string name="shiyue_streak">连续阅读</string>
"""
EN_ADD = """    <string name="shiyue_week_read">This week</string>
    <string name="shiyue_month_read">This month</string>
    <string name="shiyue_daily_avg">Daily average</string>
    <string name="shiyue_streak">Reading streak</string>
"""


def read(p: pathlib.Path) -> str:
    return p.read_text(encoding="utf-8") if p.is_file() else ""


def add_strings(path: pathlib.Path, add: str, changed: list, skipped: list) -> None:
    src = read(path)
    if not src:
        skipped.append(str(path) + " 不存在")
        return
    if "name=\"shiyue_streak\"" in src:
        return
    idx = src.rfind("</resources>")
    if idx < 0:
        skipped.append(str(path) + " 没有 </resources>")
        return
    path.write_text(src[:idx] + add + src[idx:], encoding="utf-8")
    changed.append(str(path))


def run() -> int:
    changed = []
    skipped = []

    PARSER.parent.mkdir(parents=True, exist_ok=True)
    if read(PARSER) != PARSER_KT:
        PARSER.write_text(PARSER_KT, encoding="utf-8")
        changed.append(str(PARSER))

    src = read(LOCALBOOK)
    if src:
        if "shiyueSmartNameAuthor(shiyueCleanFileName" not in src:
            if LOCALBOOK_ANCHOR in src:
                LOCALBOOK.write_text(src.replace(LOCALBOOK_ANCHOR, LOCALBOOK_PATCH, 1), encoding="utf-8")
                changed.append(str(LOCALBOOK))
            else:
                skipped.append("LocalBook.kt 找不到 analyzeNameAuthor 尾段锚点")
    else:
        skipped.append("LocalBook.kt 不存在")

    src = read(SCREEN)
    if src:
        if "shiyue_week_read" not in src:
            if SCREEN_ANCHOR in src:
                SCREEN.write_text(src.replace(SCREEN_ANCHOR, SCREEN_PATCH, 1), encoding="utf-8")
                changed.append(str(SCREEN))
            else:
                skipped.append("ReadRecordOverviewScreen.kt 找不到 StatsGridCard 锚点")
    else:
        skipped.append("ReadRecordOverviewScreen.kt 不存在")

    add_strings(STR_ZH, ZH_ADD, changed, skipped)
    add_strings(STR_EN, EN_ADD, changed, skipped)

    for s in skipped:
        print("PRUNE_WARN 20: " + s)

    if not changed:
        print("PRUNE_SAME 20: 统计四项与文件名解析已就位")
        return 0

    for c in changed:
        print("PRUNE_20: 写入 " + c)

    subprocess.run(["git", "add", "-A"], check=True)
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
    subprocess.run(
        ["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"],
        check=True,
    )
    subprocess.run(["git", "commit", "-m", "feat: 阅读统计加本周/本月/日均/连续天数 + 文件名智能解析书名作者（批次 20）"], check=True)
    subprocess.run(["git", "pull", "--rebase", "origin", "main"], check=False)
    subprocess.run(["git", "push", "origin", "HEAD:main"], check=False)
    return 0


if __name__ == "__main__":
    sys.exit(run())
