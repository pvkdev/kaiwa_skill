"""Regressions for capture layouts and numeric/symbolic listening answers."""
import unittest
from convert_singlefile import SingleFileDocument, question_images
from jlpt_coverage import coverage

class CaptureVariants(unittest.TestCase):
    def test_nested_and_sibling_images_keep_dom_order(self):
        doc=SingleFileDocument()
        doc.feed('<div class="q-item"><div class="q-body"><img src="one"><div class="vnjp-q-image"><img src="two"></div></div><aside><img src="decoration"></aside></div>')
        question=doc.root.find("q-item")[0]
        self.assertEqual([n.attrs["src"] for n in question_images(question)],["one","two"])

    def test_fifth_symbol_exempt_only_on_a_listening_diagram(self):
        q={"id":"q","correctChoiceId":"a","explanation":"Giải thích","prompt":{"text":""},"choices":[{"id":"a","text":"ア・エ・オ"},{"id":"b","text":"アオイ"}],"imageUrl":"asset://diagram"}
        paper={"mondais":[{"id":"m","instruction":"","blocks":[{"mediaItems":[],"questions":[q]}]}]}
        exam={"annotations":{"nodes":[],"audioSegments":[],"sentencePairs":{}},"content":{"choukai":paper}}
        def labels(): return [gap["detail"] for gap in coverage(exam)[1] if gap["field"]=="choiceVi"]
        self.assertEqual(labels(),["b"])
        del q["imageUrl"]
        self.assertEqual(labels(),["a","b"])


    def test_summary_uses_the_answer_for_a_requested_title_blank(self):
        q = {"id": "q", "correctChoiceId": "a", "prompt": {"text": "件名として（　）に入るのはどれか。"}, "choices": []}
        media = {"id": "m", "kind": "passage", "passage": {"jaMd": "（　）"}}
        paper = {"mondais": [{"id": "b", "instruction": "", "blocks": [{"mediaItems": [media], "questions": [q]}]}]}
        row = {"ja": "（　）", "vi": "(  )"}
        exam = {"annotations": {"nodes": [], "audioSegments": [], "sentencePairs": {"m": [row]}},
                "content": {"dokkai": paper, "choukai": {"mondais": []}}}
        def missing():
            return [g["detail"] for g in coverage(exam)[1] if g["field"] == "passagePairs"]
        self.assertEqual(missing(), ["row 1"])
        row["vi"] = "Thông báo ngày nghỉ dịp cuối năm và đầu năm mới"
        self.assertEqual(missing(), [])
        q["prompt"]["text"] = "資料に使われている記号は何ですか。"
        row["vi"] = "(  )"
        self.assertEqual(missing(), [])
