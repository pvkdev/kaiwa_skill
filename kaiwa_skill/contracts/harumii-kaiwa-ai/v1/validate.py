"""Kiểm gói Harumii Kaiwa AI Scenario Exchange 1.0.0.

    python3 -X utf8 validate.py <đường dẫn index.json>

Kiểm schema, hash, thứ tự entry, quy tắc ghép prompt_vi (mục 7 của CONTRACT.md) và độ dài UTF-16.
Không kiểm chất lượng tiếng Nhật, tiếng Việt hay độ tự nhiên của cảnh.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

CHARACTERS = {"harumi": ("Harumi", "はるみ", "nữ"), "akio": ("Akio", "あきお", "nam")}
REGISTER = {
    "casual": "thể thường thân mật.",
    "polite": "lịch sự です・ます, mềm dần theo quan hệ trong hồ sơ.",
    "business": "kính ngữ kinh doanh vừa phải.",
}
PERSONA_NOTE = ("Những gì không ghi ở đây, bạn tự nghĩ cho hợp vai và giữ nhất quán. "
                "Đừng cố lái câu chuyện về hồ sơ của mình.")
KNOWLEDGE_NOTE = ("Chỉ để tham khảo: giúp bạn hiểu người học và chọn cách nói vừa tầm. "
                  "Không bắt buộc dùng, không gò cuộc nói vào các danh sách này.")


def compile_prompt(entry):
    """Ghép prompt động của một entry theo đúng quy tắc mục 7."""
    name, name_ja, gender = CHARACTERS[entry["character"]]
    p = entry["prompt"]
    s, k = p["situation"], p["knowledge"]
    lines = ["[HỒ SƠ NHÂN VẬT]",
             f"Bạn là {name} ({name_ja}), {gender}. {p['persona']['profile_vi']}"]
    if p["persona"]["stories_vi"]:
        lines.append("Chuyện riêng có thể kể khi hợp lúc:")
        lines += ["- " + x for x in p["persona"]["stories_vi"]]
    lines += [PERSONA_NOTE,
              f"Cách nói: {REGISTER[p['persona']['register']]}",
              "",
             "[TÌNH HUỐNG]",
             s["setting_vi"],
             f"Người học: {s['learner_role_vi']}",
             "Dữ kiện bạn nắm (chỉ nói khi được hỏi hoặc khi hợp lúc):"]
    lines += ["- " + x for x in s["facts_vi"]]
    lines.append("Những hướng câu chuyện có thể đi (khơi khi cuộc nói chững lại; không phải kịch bản, "
                 "không cần đi hết; người học dẫn hướng khác thì theo):")
    lines += ["- " + x for x in s["threads_vi"]]
    lines += ["", "[KIẾN THỨC NGƯỜI HỌC ĐÃ HỌC]", KNOWLEDGE_NOTE]
    if k["grammar_ja"]:
        lines.append("Mẫu ngữ pháp trong bài: " + "、".join(k["grammar_ja"]))
    if k["key_sentences"]:
        lines.append("Câu then chốt (tiếng Nhật — nghĩa):")
        lines += [f"- {x['ja']} — {x['vi']}" for x in k["key_sentences"]]
    if k["vocabulary_ja"]:
        lines.append("Từ vựng của chặng: " + "、".join(k["vocabulary_ja"]))
    return "\n".join(lines)


SLOT = "…"


def template_fits(template, example):
    """Khuôn phải là câu ví dụ với một số đoạn thay bằng "…": mọi phần còn lại nằm trong câu ví dụ, đúng thứ tự."""
    pos = 0
    for part in template.split(SLOT):
        if not part:
            continue
        found = example.find(part, pos)
        if found < 0:
            return False
        pos = found + len(part)
    return True


def u16(text):
    return len(text.encode("utf-16-le")) // 2


LIMITS = [  # (đường dẫn trong entry, min, max) theo UTF-16
    (("learner_view", "title_vi"), 1, 60),
    (("learner_view", "moment_vi"), 30, 300),
    (("prompt", "persona", "profile_vi"), 80, 300),
    (("prompt", "situation", "setting_vi"), 60, 600),
    (("prompt", "situation", "learner_role_vi"), 10, 300),
    (("prompt", "prompt_vi"), 1, 7000),
]
LIST_LIMITS = [  # (đường dẫn danh sách, số phần tử min, max, độ dài tối đa mỗi phần tử)
    (("learner_view", "profile_points_vi"), 2, 4, 60),
    (("learner_view", "traits_vi"), 2, 3, 30),
    (("learner_view", "you_can_vi"), 3, 5, 100),
    (("prompt", "persona", "stories_vi"), 0, 2, 150),
    (("prompt", "situation", "facts_vi"), 3, 5, 300),
    (("prompt", "situation", "threads_vi"), 5, 7, 120),
]


def dig(obj, path):
    for key in path:
        obj = obj[key]
    return obj


def schema_errors(data, schema_name):
    try:
        import jsonschema
    except ImportError:
        return ["(bỏ qua kiểm schema: chưa cài jsonschema)"]
    schema = json.loads((HERE / schema_name).read_text(encoding="utf-8"))
    validator = jsonschema.Draft7Validator(schema)
    return [f"schema {'/'.join(map(str, e.path)) or '.'}: {e.message}" for e in validator.iter_errors(data)]


def check_stage(raw, meta, course_id):
    data = json.loads(raw.decode("utf-8"))
    errors = schema_errors(data, "scenarios.schema.json")
    if errors and not errors[0].startswith("(bỏ qua"):
        return errors
    if raw.startswith(b"\xef\xbb\xbf") or b"\r\n" in raw:
        errors.append("file phải UTF-8 không BOM, xuống dòng LF")
    if data["course_id"] != course_id:
        errors.append("course_id khác index.json")
    st = data["stage"]
    if (st["stage_uid"], data["revision"], st["display_code"]) != (meta["stage_uid"], meta["revision"], meta["display_code"]):
        errors.append("stage_uid, revision hoặc display_code khác index.json")
    entries = data["entries"]
    if len(entries) != meta["entry_count"]:
        errors.append(f"entry_count trong index là {meta['entry_count']}, file có {len(entries)}")
    ids = [e["id"] for e in entries]
    if len(set(ids)) != len(ids):
        errors.append("id entry bị trùng")
    if [i for i, e in enumerate(entries) if e["scope"] == "stage"] != [len(entries) - 1]:
        errors.append("phải có đúng một entry scope=stage và đứng cuối")
    events = [e["event_id"] for e in entries if e["scope"] == "group"]
    if not events or len(set(events)) != len(events) or events != sorted(events):
        errors.append("entry nhóm phải có, không trùng event_id và theo thứ tự sự kiện")
    vocab = None
    for e in entries:
        where = f"entry {e['id']}"
        if e["scope"] == "group" and e["id"] != f"grp-{e['event_id']}":
            errors.append(f"{where}: id phải là grp-{e['event_id']}")
        for path, lo, hi in LIMITS:
            n = u16(dig(e, path))
            if not lo <= n <= hi:
                errors.append(f"{where}: {'.'.join(path)} dài {n} UTF-16, cần {lo}–{hi}")
        for path, lo, hi, each in LIST_LIMITS:
            items = dig(e, path)
            if not lo <= len(items) <= hi:
                errors.append(f"{where}: {'.'.join(path)} có {len(items)} mục, cần {lo}–{hi}")
            for x in items:
                if u16(x) > each:
                    errors.append(f"{where}: một mục {'.'.join(path)} dài hơn {each}")
        persona = e["prompt"]["persona"]
        n = u16(persona["profile_vi"]) + sum(u16(x) for x in persona["stories_vi"])
        if n > 450:
            errors.append(f"{where}: hồ sơ nhân vật (profile_vi + stories_vi) dài {n}, tối đa 450")
        nv = len(e["learner_view"]["vocabulary"])
        if not 8 <= nv <= 15:
            errors.append(f"{where}: learner_view.vocabulary có {nv} từ, cần 8–15")
        k = e["prompt"]["knowledge"]
        keys = {x["ja"] for x in k["key_sentences"]}
        for sg in e["learner_view"]["suggestions"]:
            if sg["example"]["ja"] not in keys:
                errors.append(f"{where}: ví dụ của gợi ý không có trong key_sentences: {sg['example']['ja']}")
            if sg["when_vi"].lower().startswith("khi"):
                errors.append(f"{where}: when_vi là phần sau \"khi muốn\", không mở đầu bằng \"khi\": {sg['when_vi']}")
            if not template_fits(sg["template_ja"], sg["example"]["ja"]):
                errors.append(f"{where}: khuôn '{sg['template_ja']}' không cắt ra từ câu ví dụ")
        for v in e["learner_view"]["vocabulary"]:
            if v["ja"] not in k["vocabulary_ja"]:
                errors.append(f"{where}: từ khóa '{v['ja']}' không có trong danh sách từ vựng của chặng")
        for x in k["key_sentences"]:
            if not re.search(r"[぀-ヿ一-鿿]", x["ja"]):
                errors.append(f"{where}: key_sentences.ja không có chữ Nhật")
        if vocab is None:
            vocab = k["vocabulary_ja"]
        elif k["vocabulary_ja"] != vocab:
            errors.append(f"{where}: vocabulary_ja phải là cùng một danh sách từ của chặng ở mọi entry")
        if e["prompt"]["prompt_vi"] != compile_prompt(e):
            errors.append(f"{where}: prompt_vi không đúng quy tắc ghép mục 7")
    if {r["id"] for r in data["retired"]} & set(ids):
        errors.append("id trong retired vẫn còn trong entries")
    return errors


def main(index_path):
    index_path = Path(index_path)
    index = json.loads(index_path.read_bytes().decode("utf-8"))
    problems = {"index.json": schema_errors(index, "index.schema.json")}
    seen = set()
    for meta in index["stages"]:
        path = meta["path"]
        if ".." in Path(path).parts or path in seen:
            problems[path] = ["đường dẫn không hợp lệ hoặc trùng"]
            continue
        seen.add(path)
        raw = (index_path.parent / path).read_bytes()
        errs = [] if hashlib.sha256(raw).hexdigest() == meta["sha256"] else ["sha256 không khớp byte gốc"]
        problems[path] = errs + check_stage(raw, meta, index["course_id"])
    bad = 0
    for name, errs in problems.items():
        real = [e for e in errs if not e.startswith("(bỏ qua")]
        bad += len(real)
        print(("LỖI " if real else "ĐẠT ") + name)
        for e in errs:
            print("   - " + e)
    print(f"{len(index['stages'])} chặng, {sum(m['entry_count'] for m in index['stages'])} entry, {bad} lỗi")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
