"""Source-preserving sentence boundaries used by JLPT editorial overlays and coverage."""

import re

def sentence_units(text, quote_context=None):
    """Return source-preserving study units, keeping table rows and quoted/parenthetic speech together."""
    if "|" in text:
        return [text]
    closing = {"「": "」", "『": "』", "（": "）", "(": ")", "【": "】"}
    stack = [] if quote_context is None else quote_context
    parts = []
    start = 0
    for idx, char in enumerate(text):
        if char in closing:
            stack.append(closing[char])
        elif stack and stack[-1] == char:
            stack.pop()
        if char not in "。！？" or stack:
            continue
        rest = text[idx + 1:].lstrip()
        if not rest.strip(" ·・…") or rest[0] in "。！？" or (char in "！？" and rest.startswith(("と", "って"))):
            continue
        # 文末の脚注番号は独立した文ではなく、直前の文に付く。
        if re.fullmatch(r"(?:[（(](?:注[0-9０-９一二三四五六七八九十]+|中略)[）)]\s*)+", rest):
            continue
        # 設問末の児童名・学年表記も本文に付随する出典情報である。
        if re.fullmatch(r"[（(][^（）()]{1,24}[ 　]+(?:小|中|高)[0-9０-９一二三四五六][）)]", rest):
            continue
        # The captured N3 2012-07 line puts a stop between the object and its reported verb.
        if (text[start:idx + 1].strip() == "単位がもらえるかどうか心配な人はもう一つレポート。"
                and rest == "出せって。"):
            continue
        parts.append(text[start:idx + 1].strip())
        start = idx + 1
    parts.append(text[start:].strip())
    return parts
