"""Patch cited source lines and usage-choice translations in the staged N2 draft."""

import hashlib
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "contracts/v1"))
from jlpt_coverage import checklist_issues  # noqa: E402


PACKAGE = Path(__file__).parent / "stage/packages/N2/2012-12/package.json"
BASE_SHA = "adfada9d457f1f69c45c0c927ebd7dcce9cd11846cce9b8f130aad985a639267"
WRITTEN_SHA = "18578f8b59a1c68ef309e9e2352dde0a07a46c14feac6d8b9dc8705671f861ee"

CHOICES = {
    28: {"a": "Hai nước đều không nhượng bộ lập trường, nên cuộc họp bị bãi bỏ sớm hơn dự kiến.",
         "b": "Vì đã muộn, chúng tôi bãi bỏ công việc ở một chỗ dừng thích hợp.",
         "d": "Vì sức khỏe, gia đình bảo tôi bãi bỏ thuốc lá."},
    29: {"a": "Chị tôi rất vững tâm, dù có chuyện đau khổ đến đâu cũng không rơi nước mắt.",
         "c": "Vì sống ở Mỹ mười năm nên tiếng Anh của tôi khá vững tâm.",
         "d": "Tôi muốn trở thành người vững tâm, làm đến cùng điều mình đã quyết định mà không bỏ cuộc."},
    30: {"b": "Vừa nghĩ sấm bắt đầu nổi thì mưa đã nhanh chóng đổ xuống.",
         "c": "Tôi sẽ đến nhanh thôi, hãy đợi ở đó thêm một chút.",
         "d": "Mới mua được một tuần mà nó đã hỏng nhanh chóng."},
    31: {"a": "Sau khi gieo hạt, hãy lấp bằng đất rồi tưới nước.",
         "b": "Nếu đậy nồi bằng nắp, thịt bên trong sẽ dễ chín hơn.",
         "d": "Khi hâm trong lò vi sóng, hãy bịt đĩa bằng màng bọc thực phẩm."},
    32: {"a": "Tình hình kinh tế bất ổn của nước ta cuối cùng đã trở nên bình tĩnh.",
         "c": "Tốt hơn nên giữ bình tĩnh cho đến khi hạ sốt.",
         "d": "Biển có sóng cao vì bão hôm nay đã hoàn toàn bình tĩnh."},
}

CITATIONS = {
    "f18a9709-3c76-505b-8081-535947c85097": (4, "(Theo 秋田喜代美, 『読む心：書く心ーー文章の心理学入門』 [Tâm trí khi đọc, tâm trí khi viết – Nhập môn tâm lý học văn bản])"),
    "0ebbad46-adb5-5aec-87d3-d552fa0ea11f": (5, "(Theo 『色の名前』 [Tên gọi các màu sắc], do 近江源太郎 giám sát)"),
    "7bde1ec6-4b44-5f79-9eeb-f1973fff1ec3": (7, "(Theo 波多野誼余夫 và 稲垣佳世子, 『知的好奇心』 [Sự tò mò trí tuệ])"),
    "8e44bb0d-76dd-5950-9e33-339746cdca38": (14, "(Theo 吉田新一郎, 『会議の技法』 [Kỹ thuật họp])"),
    "b409e365-fd6a-5bfc-bb27-42098468e88e": (17, "(Theo 野外活動研究会, 『目からウロコの日常物観察ーー無用物から転用物まで』 [Quan sát vật dụng thường ngày – Từ đồ vô dụng đến đồ được tái sử dụng])"),
    "cbe8f562-bf31-5caa-8726-d53ce1e1126f": (12, "(Theo 榎本博明, 『社会人のための「本当の自分」づくり』 [Xây dựng cái tôi thật cho người đi làm])"),
}


def main():
    raw = PACKAGE.read_bytes()
    if hashlib.sha256(raw).hexdigest() != BASE_SHA:
        raise ValueError("Staged package changed; inspect SHA before patch")
    package = json.loads(raw)
    nodes = {node["nodeId"]: node for node in package["annotations"]["nodes"]}
    usage = next(m for m in package["content"]["mojigoi"]["mondais"] if m["mondaiNumber"] == 6)
    questions = {int(nodes[q["id"]]["locator"].split("#q-")[1].split()[0]): q
                 for block in usage["blocks"] for q in block["questions"]}
    def record(target, pointer, note):
        package["annotations"]["fields"].append({
            "targetId": target, "fieldPointer": pointer, "origin": "ai", "sourceId": "written",
            "runId": "team-N2-2012-12-r1-editorial", "model": "Codex",
            "skillVersion": "jlpt-exam-editorial-1.3", "inputSha256": WRITTEN_SHA,
            "reviewStatus": "pending", "note": note,
        })
    for number, edits in CHOICES.items():
        question = questions[number]
        for index, choice in enumerate(question["choices"]):
            if choice["id"] in edits:
                if choice.get("textVi"):
                    raise ValueError(f"Already translated q-{number}/{choice['id']}")
                choice["textVi"] = edits[choice["id"]]
                record(question["id"], f"/choices/{index}/textVi", f"#q-{number} .choice {choice['id']}; câu Nhật gốc")
    for target, (index, translation) in CITATIONS.items():
        row = package["annotations"]["sentencePairs"][target][index - 1]
        if row["vi"] is not None or "による" not in row["ja"]:
            raise ValueError(f"Citation changed: {target}/{index}")
        row["vi"] = translation
        for section in package["content"].values():
            for mondai in section["mondais"]:
                for block in mondai["blocks"]:
                    for media in block["mediaItems"]:
                        if media["id"] == target:
                            media["passage"]["viMd"] = "\n".join(r["vi"] for r in package["annotations"]["sentencePairs"][target] if r["vi"])
        record(target, "/passage/viMd", nodes[target]["locator"] + f"; citation row {index}")
    package["review"]["issues"] = [issue for issue in package["review"]["issues"] if not issue["code"].startswith("COVERAGE_")]
    package["review"]["issues"].extend(checklist_issues(package))
    data = (json.dumps(package, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    PACKAGE.write_bytes(data)
    print(PACKAGE, hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
