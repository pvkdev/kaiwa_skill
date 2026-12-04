"""Regression checks for source-preserving Japanese sentence units."""
import unittest

from jlpt_sentences import sentence_units


class SentenceUnitsTests(unittest.TestCase):
    def test_repeated_full_stop_ellipsis(self):
        self.assertEqual(sentence_units("前の文。次は言いかけで。。。最後の文。"),
                         ["前の文。", "次は言いかけで。。。", "最後の文。"])
        trailing_ellipsis = "言いかけで。。。"
        self.assertEqual(sentence_units(trailing_ellipsis), [trailing_ellipsis])

    def test_ellipsis_glyph_and_terminal_period(self):
        self.assertEqual(sentence_units("まだ……続きます。次へ。"), ["まだ……続きます。", "次へ。"])
        self.assertEqual(sentence_units("最後の文。"), ["最後の文。"])

    def test_quote_boundaries(self):
        self.assertEqual(sentence_units("「はい。」と言った。次へ。"), ["「はい。」と言った。", "次へ。"])
        self.assertEqual(sentence_units("「はい」。次へ。"), ["「はい」。", "次へ。"])

    def test_terminal_footnote_marker(self):
        annotated = "この自信は、過去の成功体験に裏打ちされている。（注3）"
        self.assertEqual(sentence_units(annotated), [annotated])
        self.assertEqual(sentence_units("最初の文。次の文。（注3）"), ["最初の文。", "次の文。（注3）"])
        self.assertEqual(sentence_units("最初の文。（注3）次の文。"), ["最初の文。", "（注3）次の文。"])
        self.assertEqual(sentence_units("受け止める。（中略）"), ["受け止める。（中略）"])
        self.assertEqual(sentence_units("人間も翼をつけたら、飛べますか。（草太　小３）"),
                         ["人間も翼をつけたら、飛べますか。（草太　小３）"])

    def test_repeated_dialogue_punctuation(self):
        reported = "単位がもらえるかどうか心配な人はもう一つレポート。出せって。"
        self.assertEqual(sentence_units("男:いや、先生が言ってたじゃない。" + reported),
                         ["男:いや、先生が言ってたじゃない。", reported])
        for text in ("何ですか？ ·", "何ですか？・・"):
            self.assertEqual(sentence_units(text), [text])
        self.assertEqual(sentence_units("何ですか？・次の項目。"), ["何ですか？", "・次の項目。"])
        self.assertEqual(sentence_units("本当？！次の話。"), ["本当？！", "次の話。"])
        self.assertEqual(sentence_units("どうして！？次の話。"), ["どうして！？", "次の話。"])


if __name__ == "__main__":
    unittest.main()
