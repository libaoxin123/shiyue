package io.legado.app.model.localBook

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
    """(?i)[\-_—\s]*(www\.[\w.\-]+|[一-龥]{2,8}(小说网|书屋|书城|电子书下载))$"""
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
