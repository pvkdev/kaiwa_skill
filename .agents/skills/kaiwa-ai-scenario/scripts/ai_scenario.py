"""Công cụ cho skill kaiwa-ai-scenario: soạn và kiểm tình huống Kaiwa AI cho chặng chủ đề V10.

Từ gốc repo (Windows dùng `py -X utf8`):
  python3 -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py build T-061
  python3 -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py check T-061
  python3 -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py review T-061
  python3 -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py preview T-061
  python3 -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py mark T-061 reviewed --note "..."
  python3 -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py queue --next 6
  python3 -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py status
  python3 -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py export
  python3 -X utf8 .agents/skills/kaiwa-ai-scenario/scripts/ai_scenario.py site

mark tự cập nhật docs/index.html (GitHub Pages) sau mỗi lần đổi trạng thái; site cập nhật thủ công.

build : dựng draft.json (khung có {{…}} để điền) và _phu/brief.md (nguồn để đọc).
check : ghép draft.json thành scenarios.json đúng hợp đồng, kiểm hợp đồng và các cảnh báo biên tập.
Script chỉ kiểm cấu trúc và truy vết, không nghiệm thu chất lượng tiếng Nhật hay độ hay của cảnh.
"""
import argparse
import collections
import datetime
import hashlib
import html
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PLAN = ROOT / "kaiwa_skill" / "planning"
CONTRACT = ROOT / "kaiwa_skill" / "contracts" / "harumii-kaiwa-ai" / "v1"
OUT = Path(os.environ.get("KAIWA_AI_DIR") or PLAN / "kaiwa_ai" / "stages")
EXPORT = Path(os.environ.get("KAIWA_AI_EXPORT") or ROOT / "kaiwa_skill" / "harumii_export" / "kaiwa-ai" / "v1")
sys.path.insert(0, str(CONTRACT))
import validate as contract  # noqa: E402

LEVEL = {"Sơ": "so", "Trung": "trung", "Thượng": "thuong"}
TRACK = {"Đời sống": "life", "Công việc": "work"}
PH = "{{%s}}"
STATUSES = ("draft", "checked", "reviewed", "needs_fix", "blocked")


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(2)


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def rel(path):
    try:
        return Path(path).relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


# ---------- nguồn ----------

def v10_rows():
    rows = [json.loads(l) for l in (PLAN / "v10" / "KAIWA_CHANG_V10.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    return {r["display_code"]: r for r in rows if r.get("stage_kind") == "topic"}


def first_existing(*paths):
    for p in paths:
        if p.exists():
            return p
    return paths[0]


def sources(code):
    lec_dir = first_existing(PLAN / "topic_lecture" / "topics" / code, PLAN / "topic_lecture" / "pilot" / code)
    st = lec_dir / "status.json"
    approved = st.exists() and read(st).get("state") == "approved"
    return {
        "lecture_dir": lec_dir, "approved": approved,
        "lecture": lec_dir / "bai-giang.md", "sources": lec_dir / "sources.json",
        "v11": first_existing(PLAN / "v11" / "stages" / code / "dialogues.json", PLAN / "v11" / "pilot" / code / "dialogues.json"),
        "v12": first_existing(PLAN / "v12" / "stages" / code / "vocabulary.json", PLAN / "v12" / "pilot" / code / "vocabulary.json"),
    }


def speaker_name(role):
    return re.split(r"[,，(]", role)[0].strip()


def make_learner_fn(row, dialogues):
    """Xác định vai người học trong một hội thoại V11, theo thứ tự ưu tiên:
    1) vai ghi rõ 'người học'; 2) vai khớp vai đầu tiên của sự kiện trong V10;
    3) tên xuất hiện ở hầu hết hội thoại của chặng; 4) vai khai báo đầu tiên.
    Đo trên các hội thoại có nhãn sẵn: đúng 2.342/2.343 khi không dùng bước 1."""
    roles0 = {e["id"]: (e.get("roles") or [""])[0].lower().strip() for e in row["events"]}
    share = collections.Counter(n for x in dialogues for n in {speaker_name(s["role_vi"]) for s in x["speakers"]})
    total = len(dialogues) or 1

    def desc(role):
        parts = re.split(r"[,，]", role, 1)
        return (parts[1] if len(parts) > 1 else parts[0]).strip().lower()

    def fn(x):
        sp = x["speakers"]
        tagged = [s["id"] for s in sp if "người học" in s["role_vi"]]
        if len(tagged) == 1:
            return tagged[0]
        r0 = roles0.get(x.get("event_id"), "")
        if r0 and r0 != "người học":
            m = [s["id"] for s in sp if r0 in s["role_vi"].lower() or (desc(s["role_vi"]) and desc(s["role_vi"]) in r0)]
            if len(m) == 1:
                return m[0]
        ranked = sorted(((share[speaker_name(s["role_vi"])] / total, s["id"]) for s in sp), reverse=True)
        if len(ranked) > 1 and ranked[0][0] >= 0.9 and ranked[1][0] < 0.6:
            return ranked[0][1]
        return sp[0]["id"] if sp else None
    return fn


def load_stage(code):
    rows = v10_rows()
    if code not in rows:
        die(f"Không có chặng chủ đề {code} trong V10")
    row = rows[code]
    src = sources(code)
    for key in ("sources", "v11", "v12"):
        if not src[key].exists():
            die(f"Thiếu {rel(src[key])}")
    lec_src = read(src["sources"])
    dia = read(src["v11"])["dialogues"]
    voc = read(src["v12"])
    names = collections.Counter(n for x in dia for n in {speaker_name(s["role_vi"]) for s in x["speakers"]})
    hero = names.most_common(1)[0][0] if names else ""
    proper = sorted({n for n in names if n and n[0].isupper() and not n.lower().startswith(("người", "nhân viên", "bạn", "khách", "anh", "chị"))})
    turn_role = {}       # (situation_uid, turn) -> 'learner' | 'other' | 'unknown'
    dia_by_uid = {}
    learner_of = make_learner_fn(row, dia)
    for x in dia:
        dia_by_uid[x["situation_uid"]] = x
        me = learner_of(x)
        for i, t in enumerate(x["turns"], 1):
            turn_role[(x["situation_uid"], i)] = "unknown" if me is None else ("learner" if t["speaker_id"] == me else "other")
    event_of = {s["uid"]: s["event_id"] for s in row["situations"]}
    examples = []
    for e in lec_src.get("examples", []):
        ref = e.get("ref") or {}
        uid = ref.get("situation_uid")
        if not uid or uid not in event_of:
            continue
        examples.append({**e, "event_id": event_of[uid], "role": turn_role.get((uid, ref.get("turn")), "unknown")})
    grammar = []
    for g in lec_src.get("grammar", []):
        for m in re.findall(r"〜[^\s、,，]+", g.get("heading", "")):
            if m not in grammar:
                grammar.append(m)
    terms = [t for g in voc["groups"] for t in g["terms"]]
    return {"code": code, "row": row, "src": src, "examples": examples, "grammar": grammar, "terms": terms,
            "dialogues": dia, "dia_by_uid": dia_by_uid, "hero": hero, "names": proper, "learner_of": learner_of}


def counterpart_genders(st, event_id):
    out = set()
    for x in st["dialogues"]:
        if x["event_id"] == event_id:
            me = st["learner_of"](x)
            for s in x["speakers"]:
                if s["id"] != me:
                    out.add(s.get("gender"))
    return out


def has_name(st, ja, vi):
    if re.search(r"[一-龯ァ-ヶぁ-ん]{1,6}さん|(?<!お客)(?<!皆)(?<!お子)様", ja):
        return True
    return any(re.search(rf"\b{re.escape(n)}\b", vi) for n in st["names"])


def counterpart_gender(st, event_id):
    g = collections.Counter()
    for x in st["dialogues"]:
        if x["event_id"] != event_id:
            continue
        me = st["learner_of"](x)
        for s in x["speakers"]:
            if s["id"] != me:
                g[s.get("gender")] += 1
    top = g.most_common(1)
    return top[0][0] if top else None


def out_dir(code):
    return OUT / code


# ---------- build ----------

def entry_skeleton(scope, event_id, character, keys):
    return {
        "id": f"grp-{event_id}" if scope == "group" else "stage",
        "scope": scope, "event_id": event_id,
        "default_mode": "practice" if scope == "group" else "real",
        "character": character,
        "view": {
            "title_vi": PH % "tên cuộc gặp, gợi khoảnh khắc (≤ 60)",
            "profile_points_vi": [PH % "2–4 gạch đầu dòng: là ai, làm gì, quan hệ với bạn (mỗi dòng ≤ 60)"],
            "traits_vi": [PH % "2–3 nét tính cách ngắn"],
            "moment_vi": PH % "ở đâu, lúc nào, không khí; vai tối thiểu của bạn nếu cảnh cần",
            "you_can_vi": [PH % "3–5 lời mời bắt đầu bằng động từ; ít nhất một mục mời kể về mình"],
            "teaser_vi": PH % "một điều thú vị chỉ lộ ra nếu hỏi tới, khớp stories_vi hoặc facts_vi; hoặc null",
            "suggestions": [{"template_ja": PH % "khuôn cắt từ example_ja, chỗ trống là …",
                             "when_vi": PH % "phần sau 'khi muốn', không mở đầu bằng 'khi'",
                             "example_ja": PH % "chép nguyên một câu trong key_sentences_ja"}],
            "vocabulary_ja": [PH % "8–15 từ trung tính lấy trong danh sách từ vựng của brief"],
        },
        "persona": {
            "profile_vi": PH % "Trong cảnh này bạn là …; 1–2 câu: là ai + tính cách, cách nói (≤ 300)",
            "stories_vi": [PH % "0–2 chuyện riêng có thể kể khi hợp lúc (mỗi chuyện ≤ 150)"],
            "register": "polite",
        },
        "situation": {
            "setting_vi": PH % "nơi, lúc, vì sao gặp, khoảng thời gian cuộc gặp",
            "learner_role_vi": PH % "vai tối thiểu của người học trong cảnh, không tuổi, năm học, tên",
            "facts_vi": [PH % "3–5 dữ kiện cần thiết, khớp hội thoại mẫu và bài giảng"],
            "threads_vi": [PH % "5–7 hướng chuyện viết rộng như chủ đề"],
        },
        "key_sentences_ja": keys,
    }


def cmd_build(code, force=False, allow_unapproved=False):
    st = load_stage(code)
    if not st["src"]["approved"] and not allow_unapproved:
        die(f"Bài giảng {code} chưa approved. Thêm --allow-unapproved nếu chủ dự án cho phép.")
    d = out_dir(code)
    draft = d / "draft.json"
    if draft.exists() and not force:
        die(f"Đã có {rel(draft)}; sửa trực tiếp, hoặc --force để dựng lại từ đầu")
    row = st["row"]
    entries = []
    for ev in row["events"]:
        keys = [e["ja"] for e in st["examples"] if e["event_id"] == ev["id"] and e["role"] != "other" and not has_name(st, e["ja"], e["vi"])]
        g = counterpart_gender(st, ev["id"])
        ch = {"female": "harumi", "male": "akio"}.get(g, PH % "harumi hoặc akio")
        entries.append(entry_skeleton("group", ev["id"], ch, list(dict.fromkeys(keys))[:10]))
    stage_keys = []
    for ev in row["events"]:
        stage_keys += [e["ja"] for e in st["examples"] if e["event_id"] == ev["id"] and e["role"] == "learner" and not has_name(st, e["ja"], e["vi"])][:2]
    entries.append(entry_skeleton("stage", None, PH % "harumi hoặc akio", list(dict.fromkeys(stage_keys))[:10]))
    write_json(draft, {"code": code, "stage_uid": row["uid"], "revision": 1, "entries": entries})
    write_brief(st, d / "_phu" / "brief.md")
    meta = {"code": code, "stage_uid": row["uid"], "status": "draft", "revision": 1,
            "inputs": {k: {"path": rel(st["src"][k]), "sha256": sha(st["src"][k])} for k in ("lecture", "sources", "v11", "v12")},
            "built_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "history": []}
    write_json(d / "_phu" / "meta.json", meta)
    print(f"Đã dựng {rel(draft)} ({len(entries)} entry) và {rel(d / '_phu' / 'brief.md')}. Đọc brief, điền mọi {{{{…}}}} rồi chạy check.")


def write_brief(st, path):
    row = st["row"]
    L = [f"# Brief Kaiwa AI · {st['code']} · {row['title']}", "",
         f"Cấp {row['level']} · {row.get('track', '')}. Vai người học trong V10: {', '.join(sorted({e['roles'][0] for e in row['events'] if e.get('roles')}))}. "
         "Tên người trong hội thoại mẫu chỉ là của bản mẫu, không đưa vào entry.", "",
         f"Mục tiêu chặng: {row.get('objective', '')}", "",
         "## Bài giảng", "", f"Đọc toàn bài: `{rel(st['src']['lecture'])}`.", "",
         "Mẫu ngữ pháp (tự đưa vào knowledge): " + "、".join(st["grammar"]), "",
         "## Nhóm tình huống", ""]
    for ev in row["events"]:
        g = counterpart_gender(st, ev["id"])
        L += [f"### {ev['id']} · {ev['name']}", "",
              f"Vai trong V10: {', '.join(ev.get('roles', []))}. Giới tính đối phương trong hội thoại mẫu: {g or 'không rõ'}.", ""]
        for s in [s for s in row["situations"] if s["event_id"] == ev["id"]]:
            x = st["dia_by_uid"].get(s["uid"])
            ctx = x["context_vi"] if x else ""
            spk = "; ".join(f"{p['role_vi']} ({p.get('gender')})" for p in x["speakers"]) if x else ""
            L.append(f"- **{s['id']} {s['title']}.** {ctx} _Vai: {spk}_")
        own = [e for e in st["examples"] if e["event_id"] == ev["id"] and e["role"] != "other" and not has_name(st, e["ja"], e["vi"])]
        if len(own) < 3:
            L += ["", f"⚠ Nhóm này chỉ có {len(own)} câu của người học không chứa tên. Bổ sung key_sentences_ja bằng câu của người học ở nhóm khác "
                  "trong cùng chặng nếu hợp cảnh, hoặc dùng câu có tên (khuôn thay tên bằng …)."]
        L += ["", "Câu của vai người học trong bài giảng (chọn key_sentences_ja và example_ja từ đây). "
              "Ghi chú: [người nghe] lấy từ hội thoại; ⚠ tên riêng = câu có tên người, chỉ dùng khi không có câu khác; "
              "dài = trên 40 ký tự, khó nhắc lại.", ""]
        for e in st["examples"]:
            if e["event_id"] == ev["id"] and e["role"] != "other":
                x = st["dia_by_uid"].get(e["ref"]["situation_uid"])
                me = None
                if x and 0 < e["ref"]["turn"] <= len(x["turns"]):
                    me = x["turns"][e["ref"]["turn"] - 1]["speaker_id"]
                listener = ", ".join(s["role_vi"] for s in x["speakers"] if s["id"] != me) if x and me else "?"
                flags = []
                if e["role"] != "learner":
                    flags.append("⚠ chưa xác định vai, tự kiểm")
                if has_name(st, e["ja"], e["vi"]):
                    flags.append("⚠ tên riêng")
                if len(e["ja"]) > 40:
                    flags.append("dài")
                L += [f"- {e['ja']}", f"  → {e['vi']}  [người nghe: {listener}]" + (" " + " · ".join(flags) if flags else "")]
        L.append("")
    L += ["## Danh sách từ vựng của chặng (V12)", "",
          "Toàn bộ danh sách tự đưa vào knowledge. `vocabulary_ja` trên màn hình chọn 8–15 từ trung tính trong đây.", ""]
    L += [f"- {t['ja']} ({t['reading']}): {t['vi']}" for t in st["terms"]]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(L) + "\n", encoding="utf-8")


# ---------- compile & check ----------

def compile_draft(code):
    st = load_stage(code)
    d = out_dir(code)
    draft = read(d / "draft.json")
    row = st["row"]
    errors = []
    by_ja = {}
    for e in st["examples"]:
        by_ja.setdefault(e["ja"], e)
    vmap = {t["ja"]: t for t in st["terms"]}
    events = {e["id"]: e for e in row["events"]}

    def sentence(ja, where):
        e = by_ja.get(ja)
        if not e:
            errors.append(f"{where}: câu không có nguyên văn trong bài giảng: {ja}")
            return {"ja": ja, "vi": "", "source": {"kind": "lecture_example", "situation_uid": row["uid"], "turn": 1}}
        return {"ja": e["ja"], "vi": e["vi"], "source": {"kind": "lecture_example", "situation_uid": e["ref"]["situation_uid"], "turn": e["ref"]["turn"]}}

    entries = []
    for de in draft["entries"]:
        where = f"entry {de['id']}"
        v, p = de["view"], de["persona"]
        vocab = []
        for x in v["vocabulary_ja"]:
            if x not in vmap:
                errors.append(f"{where}: từ '{x}' không có trong danh sách từ vựng V12 của chặng")
            else:
                vocab.append({"ja": x, "reading": vmap[x]["reading"], "vi": vmap[x]["vi"]})
        ev = events.get(de["event_id"]) if de["scope"] == "group" else None
        uids = [s["uid"] for s in row["situations"] if de["scope"] == "stage" or s["event_id"] == de["event_id"]]
        e = {
            "id": de["id"], "scope": de["scope"], "event_id": de["event_id"],
            "group_title_vi": ev["name"] if ev else None, "situation_uids": uids,
            "default_mode": de["default_mode"], "character": de["character"],
            "learner_view": {
                "title_vi": v["title_vi"], "profile_points_vi": v["profile_points_vi"], "traits_vi": v["traits_vi"],
                "moment_vi": v["moment_vi"], "you_can_vi": v["you_can_vi"], "teaser_vi": v["teaser_vi"],
                "suggestions": [{"template_ja": s["template_ja"], "when_vi": s["when_vi"],
                                 "example": sentence(s["example_ja"], where)} for s in v["suggestions"]],
                "vocabulary": vocab},
            "prompt": {
                "persona": {"profile_vi": p["profile_vi"], "stories_vi": p["stories_vi"], "register": p["register"]},
                "situation": de["situation"],
                "knowledge": {"grammar_ja": st["grammar"],
                              "key_sentences": [sentence(x, where) for x in de["key_sentences_ja"]],
                              "vocabulary_ja": [t["ja"] for t in st["terms"]]}},
        }
        if de["character"] in contract.CHARACTERS and isinstance(e["prompt"]["persona"]["register"], str) \
                and e["prompt"]["persona"]["register"] in contract.REGISTER:
            try:
                e["prompt"]["prompt_vi"] = contract.compile_prompt(e)
            except Exception as ex:  # noqa: BLE001
                errors.append(f"{where}: không ghép được prompt_vi: {ex}")
                e["prompt"]["prompt_vi"] = ""
        else:
            errors.append(f"{where}: character hoặc register không hợp lệ")
            e["prompt"]["prompt_vi"] = ""
        entries.append(e)
    doc = {"schema": "harumii.kaiwa-ai-scenarios", "schema_version": "1.0.0", "course_id": "kaiwa-main",
           "roadmap_version": "10.0", "revision": draft.get("revision", 1),
           "stage": {"stage_uid": row["uid"], "display_code": code, "level": LEVEL[row["level"]],
                     "track": TRACK.get(row.get("track"), "life"), "title_vi": row["title"]},
           "entries": entries, "retired": draft.get("retired", [])}
    return doc, errors, st


AGE = re.compile(r"\d+\s*tuổi|năm (nhất|hai|ba|tư|cuối)\b|sinh viên năm", re.I)
BEHAVIOR = re.compile(r"\b(bạn sẽ|hãy|phải|hơi lo|đừng)\b", re.I)
VERBS = ("Hỏi", "Kể", "Nói", "Nhờ", "Xin", "Trả lời", "Chia sẻ", "Thử", "Rủ", "Bàn", "Đề xuất", "Giải thích", "Mời", "Cảm ơn",
         "Chào", "Hẹn", "Báo", "Xác nhận", "Nghe", "Góp", "Đưa", "Trao đổi", "Tâm sự", "Khen", "Gợi ý", "Chọn", "Đặt", "Nêu", "Than", "Phàn nàn", "Từ chối",
         "Chỉ", "Mặc", "Xem", "Mô tả", "Cho", "So", "Đối chiếu", "Nhắc", "Hỏi lại", "Rủ", "Bày tỏ", "Khoe", "Thương lượng", "Đưa ra")
NEGATIVE_VOCAB = {"弱み", "短所", "苦手", "失敗", "欠点", "下手"}
BANNED_VI = ("người đi trước",)


def editorial_warnings(doc, st):
    W = []
    chars = collections.Counter(e["character"] for e in doc["entries"])
    if len(doc["entries"]) >= 4 and len(chars) == 1:
        W.append(f"mọi entry đều là {list(chars)[0]}; cân nhắc đổi vài vai không phụ thuộc giới tính cho đỡ đơn điệu")
    for e in doc["entries"]:
        where = f"entry {e['id']}"
        lv, pr = e["learner_view"], e["prompt"]
        if e["scope"] == "group":
            gs = counterpart_genders(st, e["event_id"])
            mine = {"harumi": "female", "akio": "male"}.get(e["character"])
            if gs and mine not in gs:
                W.append(f"{where}: hội thoại mẫu chỉ có đối phương {'/'.join(sorted(g for g in gs if g))}, entry dùng {e['character']} (được phép nếu vai không phụ thuộc giới tính)")
        wrong = {"harumi": r"(?<!tiếng )\b[Aa]nh\b", "akio": r"\b([Cc]hị|[Cc]ô)\b"}.get(e["character"])
        for s in lv["suggestions"]:
            if wrong and re.search(wrong, s["example"]["vi"]):
                W.append(f"{where}: bản dịch ví dụ xưng hô lệch giới tính nhân vật ({e['character']}): {s['example']['vi'][:50]}…; chọn câu khác nếu có")
        names_hit = [k["ja"] for k in pr["knowledge"]["key_sentences"] if has_name(st, k["ja"], k["vi"])]
        if names_hit:
            W.append(f"{where}: {len(names_hit)} câu then chốt có tên riêng ({names_hit[0][:25]}…); chỉ giữ khi không có câu khác, và khuôn phải thay tên bằng …")
        short = [k for k in pr["knowledge"]["key_sentences"] if len(k["ja"]) <= 40]
        if len(short) < 2:
            W.append(f"{where}: chỉ có {len(short)} câu then chốt ≤ 40 ký tự; chế độ Luyện tập cần vài câu đủ ngắn để nhắc lại")
        for s in lv["suggestions"]:
            if has_name(st, s["template_ja"], ""):
                W.append(f"{where}: khuôn còn tên riêng, thay bằng …: {s['template_ja']}")
        if lv["teaser_vi"] is None:
            W.append(f"{where}: chưa có teaser_vi")
        bad_start = [x for x in lv["you_can_vi"] if not x.startswith(VERBS)]
        if bad_start:
            W.append(f"{where}: you_can_vi nên mở bằng động từ: {bad_start[0]}")
        if not any(re.search(r"\b(bạn|của bạn|về bạn|chính bạn)\b", x) and x.startswith(("Kể", "Nói", "Chia sẻ", "Trả lời", "Tâm sự")) for x in lv["you_can_vi"]):
            W.append(f"{where}: nên có một mục you_can_vi mời người học kể về mình")
        for txt, label in ((pr["situation"]["learner_role_vi"], "learner_role_vi"), (lv["moment_vi"], "moment_vi"),
                           (" ".join(lv["you_can_vi"]), "you_can_vi")):
            if AGE.search(txt):
                W.append(f"{where}: {label} gán tuổi hoặc năm học cho người học: {AGE.search(txt).group(0)}")
        if BEHAVIOR.search(pr["persona"]["profile_vi"]):
            W.append(f"{where}: profile_vi có câu dặn hành vi ('{BEHAVIOR.search(pr['persona']['profile_vi']).group(0)}'); hồ sơ chỉ nói là ai và tính cách")
        if not pr["persona"]["profile_vi"].startswith("Trong cảnh này bạn là"):
            W.append(f"{where}: profile_vi nên mở bằng 'Trong cảnh này bạn là'")
        for t in pr["situation"]["threads_vi"]:
            if t.rstrip().endswith("?"):
                W.append(f"{where}: hướng chuyện viết như câu hỏi, nên viết rộng như chủ đề: {t}")
        for v in lv["vocabulary"]:
            if v["ja"] in NEGATIVE_VOCAB:
                W.append(f"{where}: từ '{v['ja']}' mang đánh giá tiêu cực, không nên gợi ý trên màn hình")
        blob = json.dumps(e, ensure_ascii=False)
        for b in BANNED_VI:
            if b in blob:
                W.append(f"{where}: có cụm '{b}' (dịch sát, đọc lạ); dùng 'anh/chị khóa trên', 'đàn anh', 'tiền bối'…")
        authored = json.dumps({"v": {k: lv[k] for k in ("title_vi", "profile_points_vi", "traits_vi", "moment_vi", "you_can_vi", "teaser_vi")},
                               "p": pr["persona"], "s": pr["situation"]}, ensure_ascii=False)
        for n in st["names"]:
            if re.search(rf"\b{re.escape(n)}\b", authored):
                W.append(f"{where}: phần tự viết có tên nhân vật mẫu '{n}'; không gán tên cho người học hay đặt tên khác cho nhân vật")
        if re.search(r"[ぁ-んァ-ヶ一-龯]+さん", pr["persona"]["profile_vi"]):
            W.append(f"{where}: profile_vi gán tên tiếng Nhật cho nhân vật; tên trong cuộc gọi luôn là Harumi hoặc Akio")
        roles = {x["ja"]: x["role"] for x in st["examples"]}
        for k in pr["knowledge"]["key_sentences"]:
            if roles.get(k["ja"]) == "other":
                W.append(f"{where}: key_sentences có câu của đối phương: {k['ja'][:30]}…")
    return W


def run_check(code, write=True):
    d = out_dir(code)
    if not (d / "draft.json").exists():
        return [f"chưa có {rel(d / 'draft.json')}; chạy build"], [], None
    text = (d / "draft.json").read_text(encoding="utf-8")
    E = []
    if "{{" in text:
        E.append(f"draft.json còn {text.count('{{')} chỗ {{{{…}}}} chưa điền")
    doc, errs, st = compile_draft(code)
    E += errs
    raw = (json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    meta = {"stage_uid": doc["stage"]["stage_uid"], "revision": doc["revision"], "display_code": code, "entry_count": len(doc["entries"])}
    found = contract.check_stage(raw, meta, "kaiwa-main")
    E += [x for x in found if not x.startswith("(bỏ qua")]
    if any(x.startswith("(bỏ qua") for x in found):
        E.append("chưa cài jsonschema nên chưa kiểm được schema hợp đồng; chạy: pip install jsonschema")
    expected = [f"grp-{ev['id']}" for ev in st["row"]["events"]] + ["stage"]
    if [e["id"] for e in doc["entries"]] != expected:
        E.append("entries phải đúng thứ tự: " + ", ".join(expected))
    W = editorial_warnings(doc, st) if not errs else []
    mp = d / "_phu" / "meta.json"
    if mp.exists():
        meta_f = read(mp)
        for k, info in meta_f.get("inputs", {}).items():
            p = ROOT / info["path"]
            if p.exists() and sha(p) != info["sha256"]:
                W.append(f"nguồn {k} đã đổi sau lần build ({info['path']}); đối chiếu lại")
    if write:
        (d / "scenarios.json").write_bytes(raw)
    return E, W, doc


def cmd_check(code):
    E, W, doc = run_check(code)
    if doc:
        sizes = ", ".join(f"{e['id']} {len(e['prompt'].get('prompt_vi', ''))}" for e in doc["entries"])
        print(f"{code}: {len(doc['entries'])} entry · prompt_vi: {sizes}")
    for e in E:
        print("LỖI      " + e)
    for w in W:
        print("CẢNH BÁO " + w)
    mp = out_dir(code) / "_phu" / "meta.json"
    if not E and mp.exists():
        m = read(mp)
        if m["status"] in ("draft", "needs_fix"):
            m["status"] = "checked"
            m["history"].append({"at": now(), "state": "checked"})
            write_json(mp, m)
    print(("ĐẠT" if not E else "CHƯA ĐẠT") + f" · {len(E)} lỗi · {len(W)} cảnh báo" + (f" · đã ghi {rel(out_dir(code) / 'scenarios.json')}" if doc else ""))
    sys.exit(1 if E else 0)


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


# ---------- review / preview ----------

def cmd_review(code):
    E, W, doc = run_check(code)
    st = load_stage(code)
    names = {"harumi": "Harumi (はるみ, nữ)", "akio": "Akio (あきお, nam)"}
    L = [f"# Bản rà Kaiwa AI · {code} · {doc['stage']['title_vi']}", "",
         f"Check: {len(E)} lỗi, {len(W)} cảnh báo.", ""]
    L += [f"- LỖI {x}" for x in E] + [f"- CẢNH BÁO {x}" for x in W] + [""]
    for e in doc["entries"]:
        lv, pr = e["learner_view"], e["prompt"]
        L += [f"## {e['id']} · {e['group_title_vi'] or 'Cuối chặng'} · mặc định {e['default_mode']} · {names.get(e['character'], e['character'])}", ""]
        if e["scope"] == "group":
            L.append("**Nguồn (hội thoại mẫu của nhóm):**")
            for s in [s for s in st["row"]["situations"] if s["event_id"] == e["event_id"]]:
                x = st["dia_by_uid"].get(s["uid"])
                L.append(f"- {s['title']}: {x['context_vi'] if x else ''}")
            L.append("")
        L += ["**Màn hình user**", "", f"{lv['title_vi']}", ""] + [f"- {x}" for x in lv["profile_points_vi"]]
        L += ["", "Tính cách: " + " · ".join(lv["traits_vi"]), "", lv["moment_vi"], "", "Bạn có thể:"]
        L += [f"- {x}" for x in lv["you_can_vi"]]
        L += ["", f"Điều thú vị: {lv['teaser_vi']}", "", "Gợi ý cách nói:"]
        for s in lv["suggestions"]:
            L += [f"- Dùng {s['template_ja']} khi muốn {s['when_vi']}", f"  Ví dụ: {s['example']['ja']} → {s['example']['vi']}"]
        L += ["", "Từ: " + "、".join(v["ja"] for v in lv["vocabulary"]), "", "**Phần động gửi AI**", "", "```text", pr.get("prompt_vi", ""), "```", ""]
    print("\n".join(L))


def mode_prompts():
    t = (CONTRACT / "CONTRACT.md").read_text(encoding="utf-8")
    blocks = re.findall(r"### 6\.\d [^\n]*\n\n```text\n(.*?)```", t, re.S)
    return {"real": blocks[0].strip(), "practice": blocks[1].strip()}


def cmd_preview(code):
    p = out_dir(code) / "scenarios.json"
    if not p.exists():
        die("Chưa có scenarios.json; chạy check trước")
    doc = read(p)
    modes = mode_prompts()
    fill = lambda t: t.replace("{{learner.name}}", "Minh").replace("{{learner.gender}}", "nam").replace("{{learner.level}}", "N3")
    NAME = {"harumi": ("Harumi", "はるみ", "female"), "akio": ("Akio", "あきお", "male")}
    H = html.escape
    cards = []
    for i, e in enumerate(doc["entries"]):
        lv, n = e["learner_view"], NAME[e["character"]]
        kind = "Cuối chặng" if e["scope"] == "stage" else f"Nhóm {int(e['event_id'][1:])} · {H(e['group_title_vi'])}"
        pp = "".join(f"<li>{H(x)}</li>" for x in lv["profile_points_vi"])
        yc = "".join(f"<li>{H(x)}</li>" for x in lv["you_can_vi"])
        sg = "".join(f"<li><div><span class='k'>Dùng</span> <span class='tpl' lang='ja'>{H(s['template_ja'])}</span></div><div class='when'><span class='k'>khi muốn</span> {H(s['when_vi'])}</div><div class='k exl'>Ví dụ</div><h5 lang='ja'>{H(s['example']['ja'])}</h5><h6>→ {H(s['example']['vi'])}</h6></li>" for s in lv["suggestions"])
        vb = "".join(f"<span class='chip'><b lang='ja'>{H(v['ja'])}</b> <i>{H(v['reading'])}</i> · {H(v['vi'])}</span>" for v in lv["vocabulary"])
        teaser = f"<div class='teaser'><b>Điều thú vị</b> {H(lv['teaser_vi'])}</div>" if lv["teaser_vi"] else ""
        tabs = panes = ""
        for m, label in (("practice", "Luyện tập"), ("real", "Thực chiến"), ("dyn", "Chỉ phần động")):
            on = " on" if m == e["default_mode"] else ""
            tabs += f"<button class='tab{on}' data-c='{i}' data-m='{m}'>{label}{' (mặc định)' if on else ''}</button>"
            txt = e["prompt"]["prompt_vi"] if m == "dyn" else fill(modes[m]) + "\n\n" + e["prompt"]["prompt_vi"]
            panes += f"<pre class='pane{on}' data-c='{i}' data-m='{m}'>{H(txt)}</pre><div class='len{on}' data-c='{i}' data-m='{m}'>{len(txt):,} ký tự</div>"
        cards.append(f"<section class='card'><div class='kind'>{kind}</div><div class='cols'><div class='user'><div class='label'>Màn hình user</div>"
                     f"<h3>{H(lv['title_vi'])}</h3><div class='who'><span class='av {n[2]}'>{n[1][0]}</span><div><b>Bạn sẽ gặp {n[0]} ({n[1]})</b><small>{' · '.join(H(x) for x in lv['traits_vi'])}</small></div></div>"
                     f"<ul class='pp'>{pp}</ul><p class='moment'>{H(lv['moment_vi'])}</p><div class='sub'>Bạn có thể</div><ul class='pts'>{yc}</ul>{teaser}"
                     f"<details open><summary>Gợi ý cách nói ({len(lv['suggestions'])})</summary><ul class='sg'>{sg}</ul></details>"
                     f"<details><summary>Từ có thể dùng ({len(lv['vocabulary'])})</summary><div class='chips'>{vb}</div></details>"
                     f"<div class='btns'><span class='b{' d' if e['default_mode'] == 'practice' else ''}'>Luyện tập</span><span class='b{' d' if e['default_mode'] == 'real' else ''}'>Thực chiến</span></div></div>"
                     f"<div class='ai'><div class='label'>Prompt gửi AI</div><div class='tabs'>{tabs}</div>{panes}</div></div></section>")
    css = """body{margin:0;font-family:"Segoe UI",Arial,"Helvetica Neue","Noto Sans","Yu Gothic UI",Meiryo,sans-serif;background:#f3f6f2;color:#1d2a24;line-height:1.55}
header,main{max-width:1240px;margin:auto;padding:20px 24px}header h1{font-size:21px;margin:0}.card{background:#fff;border:1px solid #dfe7de;border-radius:16px;margin:16px 0;padding:18px 20px}
.kind{font-size:12px;font-weight:700;color:#2e7057;text-transform:uppercase;margin-bottom:10px}.cols{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:22px}@media(max-width:900px){.cols{grid-template-columns:1fr}}
.label{font-size:11px;color:#667870;text-transform:uppercase;letter-spacing:.06em;margin-bottom:8px}.user{background:#f7faf6;border-radius:12px;padding:14px 16px}h3{margin:4px 0 8px;font-size:17px}
.who{display:flex;gap:10px;align-items:center}.who small{display:block;color:#667870;font-size:12px}.av{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;color:#fff;font-weight:700}.av.female{background:#d0789a}.av.male{background:#4f78c4}
.pp,.pts{margin:6px 0 6px 18px;padding:0;font-size:14px}.moment{font-size:14px;color:#41524a}.sub{font-size:13px;font-weight:650;margin-top:8px}.teaser{background:#fff6e5;border:1px solid #f0dcb0;border-radius:10px;padding:8px 10px;font-size:13.5px;margin:8px 0}.teaser b{color:#9a6a10;margin-right:6px}
details{margin:6px 0;font-size:14px}summary{cursor:pointer;color:#2e7057;font-weight:600}.sg{list-style:none;padding:0}.sg li{background:#fff;border-radius:8px;padding:8px 10px;margin:6px 0;font-size:14px}.k{color:#667870}.tpl{font-weight:650}.when{font-size:13.5px}.exl{font-size:12px;margin-top:6px}
.sg h5{margin:2px 0 0;font-size:15px;font-weight:500}.sg h6{margin:2px 0 0;font-size:13px;font-weight:400;color:#5d6e66}.chips{display:flex;flex-wrap:wrap;gap:6px}.chip{background:#fff;border:1px solid #dfe7de;border-radius:8px;padding:3px 8px;font-size:12.5px}.chip i{color:#667870;font-style:normal}
.btns{display:flex;gap:8px;margin-top:12px}.b{flex:1;text-align:center;padding:8px;border-radius:10px;border:1px solid #2e7057;color:#2e7057;font-size:13px;font-weight:600}.b.d{background:#2e7057;color:#fff}
.tabs{display:flex;gap:6px;margin-bottom:8px;flex-wrap:wrap}.tab{border:1px solid #dfe7de;background:#fff;border-radius:9px;padding:6px 12px;cursor:pointer;font-size:13px}.tab.on{background:#e5f1e9;border-color:#2e7057;color:#2e7057;font-weight:650}
pre{display:none;font-family:inherit;white-space:pre-wrap;word-break:break-word;background:#1d2a24;color:#e6efe9;border-radius:12px;padding:14px;font-size:12.5px;max-height:620px;overflow:auto;margin:0}pre.on{display:block}.len{display:none;font-size:12px;color:#667870;margin-top:6px}.len.on{display:block}"""
    page = (f"<!DOCTYPE html><html lang='vi'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Kaiwa AI · {code}</title><style>{css}</style></head><body>"
            f"<header><h1>Kaiwa AI · {code} · {H(doc['stage']['title_vi'])}</h1><p>Xem trước ghép từ scenarios.json. Người học mẫu: Minh, nam, N3.</p></header><main>{''.join(cards)}</main>"
            "<script>document.querySelectorAll('.tab').forEach(t=>t.addEventListener('click',()=>{const c=t.dataset.c,m=t.dataset.m;document.querySelectorAll(`[data-c=\"${c}\"]`).forEach(x=>x.classList.toggle('on',x.dataset.m===m));}));</script></body></html>")
    out = out_dir(code) / "PREVIEW.html"
    out.write_text(page, encoding="utf-8", newline="\n")
    print(f"Đã ghi {rel(out)}")


# ---------- trạng thái ----------

def refresh_site():
    """Cập nhật docs/index.html (GitHub Pages) với mọi chặng checked/reviewed."""
    import subprocess
    if os.environ.get("KAIWA_AI_DIR"):
        print("(bỏ qua cập nhật trang: đang chạy với KAIWA_AI_DIR thử nghiệm)")
        return
    if not (ROOT / "tools" / "build_review_site.py").exists() or not (ROOT / "docs" / "index.html").exists():
        print("(bỏ qua cập nhật trang: thư mục này không có tools/build_review_site.py hoặc docs/index.html, ví dụ gói làm việc ở máy khác)")
        return
    r = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "tools" / "build_review_site.py"), "--kaiwa-ai"],
                       cwd=str(ROOT), capture_output=True, text=True)
    print((r.stdout or "").strip() or (r.stderr or "").strip()[-400:])
    if r.returncode:
        print("CẢNH BÁO chưa cập nhật được docs/index.html; chạy lại: python3 -X utf8 tools/build_review_site.py --kaiwa-ai")


def cmd_mark(code, status, note, site=True):
    mp = out_dir(code) / "_phu" / "meta.json"
    if not mp.exists():
        die("Chưa build")
    if status == "reviewed":
        E, W, _ = run_check(code)
        if E:
            die(f"Còn {len(E)} lỗi check; không thể mark reviewed")
    m = read(mp)
    m["status"] = status
    m["history"].append({"at": now(), "state": status, **({"note": note} if note else {})})
    write_json(mp, m)
    print(f"{code}: {status}")
    if site:
        refresh_site()


def stage_status(code):
    mp = out_dir(code) / "_phu" / "meta.json"
    return read(mp)["status"] if mp.exists() else None


def cmd_queue(n):
    rows = v10_rows()
    todo = []
    for code in sorted(rows, key=lambda c: rows[c].get("roadmap_order", 0)):
        s = stage_status(code)
        if s in ("draft", "needs_fix", "checked"):
            todo.append((0, code, s))
        elif s is None:
            src = sources(code)
            if src["approved"] and src["v11"].exists() and src["v12"].exists():
                todo.append((1, code, "chờ"))
    todo.sort(key=lambda x: x[0])
    for _, code, s in todo[:n]:
        print(f"{code}\t{s}\t{rows[code]['title']}")
    print(f"... tổng {len(todo)} chặng trong hàng đợi")


def cmd_status():
    rows = v10_rows()
    c = collections.Counter()
    for code in rows:
        s = stage_status(code)
        if s is None:
            src = sources(code)
            s = "chờ" if src["approved"] and src["v11"].exists() and src["v12"].exists() else "chưa đủ nguồn"
        c[s] += 1
    for k, v in sorted(c.items()):
        print(f"{k:16}{v}")


def cmd_export():
    rows = v10_rows()
    stages = []
    for code in sorted(rows, key=lambda c: rows[c].get("roadmap_order", 0)):
        if stage_status(code) != "reviewed":
            continue
        E, W, doc = run_check(code)
        if E:
            print(f"BỎ QUA {code}: còn lỗi check")
            continue
        raw = (out_dir(code) / "scenarios.json").read_bytes()
        rp = f"stages/{doc['stage']['stage_uid']}/r{doc['revision']:04d}/scenarios.json"
        (EXPORT / rp).parent.mkdir(parents=True, exist_ok=True)
        (EXPORT / rp).write_bytes(raw)
        stages.append({"stage_uid": doc["stage"]["stage_uid"], "display_code": code, "revision": doc["revision"],
                       "path": rp, "sha256": hashlib.sha256(raw).hexdigest(), "entry_count": len(doc["entries"])})
    if not stages:
        die("Chưa có chặng reviewed để xuất")
    write_json(EXPORT / "index.json", {"schema": "harumii.kaiwa-ai-index", "schema_version": "1.0.0", "course_id": "kaiwa-main",
                                       "roadmap_version": "10.0", "stages": stages})
    sys.exit(contract.main(str(EXPORT / "index.json")))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("code"); b.add_argument("--force", action="store_true"); b.add_argument("--allow-unapproved", action="store_true")
    for name in ("check", "review", "preview"):
        sub.add_parser(name).add_argument("code")
    m = sub.add_parser("mark"); m.add_argument("code"); m.add_argument("status", choices=STATUSES); m.add_argument("--note", default="")
    m.add_argument("--no-site", action="store_true", help="không cập nhật docs/index.html sau khi đổi trạng thái")
    sub.add_parser("site")
    q = sub.add_parser("queue"); q.add_argument("--next", type=int, default=10)
    sub.add_parser("status"); sub.add_parser("export")
    a = ap.parse_args()
    if a.cmd == "build":
        cmd_build(a.code, a.force, a.allow_unapproved)
    elif a.cmd == "check":
        cmd_check(a.code)
    elif a.cmd == "review":
        cmd_review(a.code)
    elif a.cmd == "preview":
        cmd_preview(a.code)
    elif a.cmd == "mark":
        cmd_mark(a.code, a.status, a.note, not a.no_site)
    elif a.cmd == "site":
        refresh_site()
    elif a.cmd == "queue":
        cmd_queue(a.next)
    elif a.cmd == "status":
        cmd_status()
    elif a.cmd == "export":
        cmd_export()


if __name__ == "__main__":
    main()
