#!/usr/bin/env python3
"""Công cụ cho skill kaiwa-topic-lecture.

Từ gốc repo:
  py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py brief T-002
  py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py trace T-002
  py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py check T-002
  py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py preview T-002 S-011 H-020
  py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py preview --level Sơ

Chạy hàng loạt:
  ... lecture.py status [--level Sơ]
  ... lecture.py queue --level Sơ --next 5
  ... lecture.py claim T-002 --owner worker-so
  ... lecture.py claim T-002 --owner reviewer-1 --review
  ... lecture.py mark T-002 drafted --owner worker-so
  ... lecture.py mark T-002 approved --owner reviewer-1   (hoặc needs_fix)
  ... lecture.py mark T-002 blocked --owner root --note "<lý do>"
  ... lecture.py adopt T-002 S-011        (đưa bài có sẵn chưa có status.json vào luồng)
  ... lecture.py plan --writes 2          (việc kế tiếp: sửa → rà → viết mới)
  ... lecture.py metrics                  (tỷ lệ lệch gần nhất; mã thoát 3 khi vượt ngưỡng)

Thư mục bài: kaiwa_skill/planning/topic_lecture/topics/<mã>/; bài pilot cũ có thể còn ở pilot/<mã>/.
Đặt KAIWA_LECTURE_DIR để trỏ mọi bài vào một thư mục khác.
Script chỉ kiểm định dạng, truy vết và trạng thái, không nghiệm thu tiếng Nhật.
"""
import argparse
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
V10 = PLAN / "v10" / "KAIWA_CHANG_V10.jsonl"
BASE = PLAN / "topic_lecture"
TOPICS = BASE / "topics"
PILOT = BASE / "pilot"
OUT = PILOT  # giữ tương thích với bản cũ
SKILL = "kaiwa-topic-lecture"
SKILL_MD = ROOT / ".agents" / "skills" / SKILL / "SKILL.md"

H2_REQUIRED = ["Tổng quan chủ đề", "Mẫu ngữ pháp cần nắm", "Các tình huống có thể gặp", "Tổng kết"]
H2_OPTIONAL = "Lưu ý thực tế"
STATES = ("drafting", "drafted", "in_review", "needs_fix", "approved", "blocked")
MAX_FIX_ROUNDS = 2  # sau số lần needs_fix này, plan đưa chủ đề sang mục cần root xem
LEVELS = ("Sơ", "Trung", "Thượng")
JA = re.compile(r"[぀-ヿ一-鿿]")
JA_RUN = re.compile(r"[぀-ヿ一-鿿]{2,}")
KANA = re.compile(r"[぀-ヿ]")

FORBIDDEN = [
    (re.compile(r"chặng", re.I), "từ 'chặng' (người học đọc phải là 'chủ đề')"),
    (re.compile(r"\bV1[0-9]\b"), "nhãn phiên bản V1x"),
    (re.compile(r"\b[STH]-\d{3}\b"), "mã chủ đề"),
    (re.compile(r"\bB\d{2}\b"), "mã sách"),
    (re.compile(r"\bS0\d{2}\b"), "mã tình huống"),
    (re.compile(r"NotebookLM|kịch bản", re.I), "từ biên tập nội bộ"),
]
AI_TICS = [
    (re.compile(r"[Tt]hấy chưa"), "'Thấy chưa'"),
    (re.compile(r"[Nn]ghe quen không"), "'Nghe quen không'"),
    (re.compile(r"[Kk]hông phải[^.!?\n]{0,60}[.!?]\s*[Mm]à là"), "lối 'Không phải X. Mà là Y.'"),
    (re.compile(r"[Kk]hông chỉ[^.!?\n]{0,60}mà còn"), "lối 'không chỉ… mà còn…'"),
    (re.compile(r"hành trình|bí quyết|chìa khóa|tuyệt vời", re.I), "từ sáo rỗng"),
    (re.compile(r"[Hh]ãy cùng|thôi nào|[Cc]húc bạn"), "lời cổ vũ"),
    (re.compile(r"[Tt]rong bài (này|viết này),? (chúng ta|mình) sẽ"), "mở bài kiểu 'Trong bài này… sẽ'"),
    (re.compile(r"—"), "dấu gạch dài"),
    (re.compile(r"[Mm]ạch câu chuyện|[Cc]âu chuyện bắt đầu từ"), "câu dẫn kiểu tóm tắt máy"),
]
ABSOLUTE = re.compile(r"luôn là|luôn dùng|luôn phải|luôn luôn|duy nhất|lúc nào cũng|bao giờ cũng|không bao giờ|"
                      r"chỉ có thể|bắt buộc phải|cứ mời|cứ nói", re.I)
NEXT_ACTION = {
    "drafting": "Người viết soạn hoặc sửa bài theo skill, chạy trace và check, rồi mark drafted.",
    "drafted": "Chờ một phiên khác rà bằng kaiwa-topic-lecture-review.",
    "in_review": "Người rà ghi review.json, validate, rồi mark approved hoặc needs_fix.",
    "needs_fix": "Người viết claim lại, sửa theo review.json, trace, check, mark drafted.",
    "approved": "Xong. Chỉ mở lại khi chủ dự án yêu cầu.",
    "blocked": "Tạm dừng, chờ chủ dự án quyết. Xem ghi chú cuối trong history.",
}


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(2)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def rel(path):
    p = Path(path).resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return p.as_posix()


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def all_topics():
    rows = []
    for line in V10.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            if row.get("stage_kind") == "topic":
                rows.append(row)
    rows.sort(key=lambda r: (LEVELS.index(r["level"]) if r["level"] in LEVELS else 9, r.get("level_order") or 0))
    return rows


def load_stage(code):
    for line in V10.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            if row.get("display_code") == code:
                if row.get("stage_kind") != "topic":
                    die(f"{code} không phải chủ đề topic")
                return row
    die(f"Không thấy {code} trong {rel(V10)}")


def find_input(kind, code, name):
    for sub in ("stages", "pilot"):
        path = PLAN / kind / sub / code / name
        if path.exists():
            return path
    return None


def load_v11(code):
    path = find_input("v11", code, "dialogues.json")
    if not path:
        die(f"Chưa có hội thoại V11 cho {code}")
    return path, json.loads(path.read_text(encoding="utf-8"))["dialogues"]


def load_v13(code):
    path = find_input("v13", code, "shadowing.json")
    if not path:
        return None, []
    return path, json.loads(path.read_text(encoding="utf-8")).get("items", [])


def lecture_dir(code):
    env = os.environ.get("KAIWA_LECTURE_DIR")
    if env:
        return Path(env) / code
    for d in (TOPICS, PILOT):
        if (d / code).exists():
            return d / code
    return TOPICS / code


def load_status(code):
    p = lecture_dir(code) / "status.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


# ---------- brief ----------

def cmd_brief(code):
    stage = load_stage(code)
    v11_path, dialogues = load_v11(code)
    _, shadow = load_v13(code)
    by_uid = {d["situation_uid"]: d for d in dialogues}
    print(f"# {code} · {stage['level']} · {stage.get('track', '')} · {stage['title']}")
    print(f"Cụm: {stage.get('cluster_title', '')}")
    print(f"Mục tiêu: {stage.get('objective', '')}")
    for k in stage.get("knowledge_focus") or []:
        print(f"- {k}")
    if stage.get("coverage_note"):
        print(f"coverage_note: {stage['coverage_note']}")
    research = v11_path.parent / "RESEARCH.md"
    if research.exists():
        print(f"Hồ sơ nguồn V11: {rel(research)}")
    events = {e["id"]: e for e in stage["events"]}
    num = {s["id"]: i for i, s in enumerate(stage["situations"], 1)}
    current = None
    for i, s in enumerate(stage["situations"], 1):
        if s["event_id"] != current:
            current = s["event_id"]
            e = events.get(current, {})
            print(f"\n## {current} {e.get('name', '')} · vai: {', '.join(e.get('roles', []))}")
        cont = ", ".join(f"tình huống {num.get(c, c)}" for c in s.get("continues_from", []))
        print(f"\n{i}. [{s['id']} · {s['branch']}{' · nối tiếp ' + cont if cont else ''}] {s['title']}")
        d = by_uid.get(s["uid"])
        if not d:
            print("   (chưa có hội thoại V11)")
            continue
        if d.get("context_vi"):
            print(f"   Bối cảnh: {d['context_vi']}")
        roles = {sp["id"]: sp.get("role_vi", sp["id"]) for sp in d.get("speakers", [])}
        for n, t in enumerate(d["turns"], 1):
            print(f"   {n}. [{roles.get(t['speaker_id'], t['speaker_id'])}] {t['ja']}")
            print(f"      → {t['vi']}")
    if shadow:
        print("\n## Shadowing V13")
        for it in shadow:
            for t in it.get("turns", []):
                print(f"- {it['id']}: {t['ja']} → {t['vi']}")


# ---------- parse ----------

def parse(text):
    lines = text.splitlines()
    doc = {"h1": [], "h2": [], "pairs": [], "errors": [], "warnings": [],
           "sections": {}, "situations": [], "grammar_h3": [], "opening": ""}
    h2 = None
    h3 = None
    pending = None
    in_fence = False
    for no, raw in enumerate(lines, 1):
        line = raw.rstrip()
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        stripped = line.strip()
        if h2 and not re.match(r"^#{1,3} ", line):
            doc["sections"][h2].append(line)
            if h2 == "Mẫu ngữ pháp cần nắm" and doc["grammar_h3"] and h3:
                doc["grammar_h3"][-1]["body"].append(line)
        if pending and stripped and not stripped.startswith("###### "):
            doc["errors"].append(f"dòng {pending[1]}: câu Nhật H5 không có bản dịch H6 ngay sau")
            pending = None
        if stripped.startswith(">"):
            doc["errors"].append(f"dòng {no}: không dùng blockquote")
        if "<!--" in stripped:
            doc["errors"].append(f"dòng {no}: không chèn chú thích HTML vào bài")
        if line.startswith("###### "):
            vi = line[7:].strip()
            if not pending:
                doc["errors"].append(f"dòng {no}: H6 không đứng sau một câu Nhật H5")
                continue
            if not vi.startswith("→ "):
                doc["errors"].append(f"dòng {no}: bản dịch H6 phải mở đầu bằng '→ '")
            if KANA.search(vi):
                doc["warnings"].append(f"dòng {no}: bản dịch có chữ kana")
            doc["pairs"].append({"ja": pending[0], "vi": vi[2:].strip() if vi.startswith("→ ") else vi,
                                 "line": pending[1], "section": h2 or "", "h3": h3 or ""})
            pending = None
            continue
        if line.startswith("##### "):
            ja = line[6:].strip()
            if not JA.search(ja):
                doc["errors"].append(f"dòng {no}: H5 phải là câu tiếng Nhật")
            pending = (ja, no)
            continue
        if line.startswith("#### "):
            doc["warnings"].append(f"dòng {no}: bài không dùng H4")
        m = re.match(r"^(#{1,3}) (.+)$", line)
        if m:
            level, title = len(m.group(1)), m.group(2).strip()
            if level == 1:
                doc["h1"].append(title)
            elif level == 2:
                h2, h3 = title, None
                doc["h2"].append(title)
                doc["sections"].setdefault(title, [])
            else:
                h3 = title
                if h2 == "Mẫu ngữ pháp cần nắm":
                    doc["grammar_h3"].append({"heading": title, "line": no, "body": []})
            continue
        if h2 is None and doc["h1"] and stripped:
            doc["opening"] += stripped + " "
        if h2:
            sm = re.match(r"^\*\*(\d+)\.\s+(.+?)\*\*", stripped)
            if h2 == "Các tình huống có thể gặp" and sm:
                doc["situations"].append({"no": int(sm.group(1)), "title": sm.group(2).rstrip("."), "line": no})
    if pending:
        doc["errors"].append(f"dòng {pending[1]}: câu Nhật H5 không có bản dịch H6 ngay sau")
    return doc


def learner_text(text):
    return re.sub(r"```.*?```", "", text, flags=re.S)


def prose_before_summary(text):
    """Lời văn (bỏ dòng H5/H6) phía trên mục Tổng kết."""
    head = text.split("\n## Tổng kết")[0]
    return "\n".join(l for l in head.splitlines() if not l.startswith("##### ") and not l.startswith("###### "))


# ---------- trace ----------

def norm(s):
    return re.sub(r"\s+", "", s or "")


def match_sources(pair, dialogues, shadow):
    ja = norm(pair["ja"])
    for d in dialogues:
        for i, t in enumerate(d["turns"], 1):
            if ja and ja in norm(t["ja"]):
                return "v11", {"situation_uid": d["situation_uid"], "turn": i}, t
    for it in shadow:
        for t in it.get("turns", []):
            if ja and ja in norm(t["ja"]):
                return "v13", {"item_id": it["id"]}, t
    return None, None, None


def vi_matches(vi, src_vi):
    a, b = norm(vi).rstrip("."), norm(src_vi).rstrip(".")
    return a == b or (a and a in b)


def cmd_trace(code):
    stage = load_stage(code)
    v11_path, dialogues = load_v11(code)
    v13_path, shadow = load_v13(code)
    folder = lecture_dir(code)
    md = folder / "bai-giang.md"
    if not md.exists():
        die(f"Chưa có {rel(md)}")
    doc = parse(md.read_text(encoding="utf-8"))
    src_path = folder / "sources.json"
    old = json.loads(src_path.read_text(encoding="utf-8")) if src_path.exists() else {}
    old_ex = {norm(e["ja"]): e for e in old.get("examples", [])}
    examples, seen = [], set()
    counts = {}
    for p in doc["pairs"]:
        key = norm(p["ja"])
        if key in seen:
            continue
        seen.add(key)
        prev = old_ex.get(key, {})
        origin, ref, turn = match_sources(p, dialogues, shadow)
        entry = {"ja": p["ja"], "vi": p["vi"], "section": p["section"]}
        if origin:
            entry.update(origin=origin, ref=ref)
            if vi_matches(p["vi"], turn["vi"]):
                entry["vi_note"] = prev.get("vi_note", "giữ nguyên")
            else:
                entry["source_vi"] = turn["vi"]
                entry["vi_note"] = prev.get("vi_note") if prev.get("vi_note") not in (None, "giữ nguyên") else ""
        elif prev.get("origin") in ("book", "web", "new") and prev.get("origin_note") is not None:
            entry.update({k: prev[k] for k in ("origin", "ref", "origin_note") if k in prev})
            entry["vi_note"] = prev.get("vi_note", "")
        else:
            entry.update(origin="new", origin_note=prev.get("origin_note", ""), vi_note=prev.get("vi_note", ""))
        counts[entry["origin"]] = counts.get(entry["origin"], 0) + 1
        examples.append(entry)
    old_gr = {g["heading"]: g for g in old.get("grammar", [])}
    grammar = [{"heading": g["heading"],
                "jlpt_hint": old_gr.get(g["heading"], {}).get("jlpt_hint", ""),
                "bunpou_ref": old_gr.get(g["heading"], {}).get("bunpou_ref", "")}
               for g in doc["grammar_h3"]]
    data = {
        "code": code,
        "stage_uid": stage["uid"],
        "title": stage["title"],
        "level": stage["level"],
        "skill": SKILL,
        "status": old.get("status", "draft"),
        "inputs": {
            "v11": rel(v11_path), "v11_sha256": sha256(v11_path),
            **({"v13": rel(v13_path), "v13_sha256": sha256(v13_path)} if v13_path else {}),
            "bai_giang_sha256": sha256(md),
        },
        "examples": examples,
        "grammar": grammar,
        "practical_notes": old.get("practical_notes", []),
        "notes": old.get("notes", []),
    }
    write_json(src_path, data)
    print(f"Đã ghi {rel(src_path)}: {len(examples)} câu · " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    for e in examples:
        if e["origin"] == "new" and not e.get("origin_note"):
            print(f"  câu mới chưa ghi lý do: {e['ja']}")
        if e.get("source_vi") is not None and not e.get("vi_note"):
            print(f"  bản dịch khác nguồn, cần vi_note: {e['ja']}")


# ---------- check ----------

def run_check(code):
    """Trả về (doc, lỗi, cảnh báo, dòng tóm tắt)."""
    stage = load_stage(code)
    _, dialogues = load_v11(code)
    folder = lecture_dir(code)
    md_path = folder / "bai-giang.md"
    if not md_path.exists():
        return None, [f"chưa có {rel(md_path)}"], [], code
    text = md_path.read_text(encoding="utf-8")
    doc = parse(text)
    E, W = doc["errors"], doc["warnings"]

    if len(doc["h1"]) != 1:
        E.append("bài phải có đúng một tiêu đề H1")
    elif doc["h1"][0] != stage["title"]:
        W.append(f"H1 khác tên chủ đề V10: '{stage['title']}'")
    if not doc["opening"].strip():
        W.append("thiếu đoạn mở đầu trước mục Tổng quan")

    expected_a = H2_REQUIRED
    expected_b = H2_REQUIRED[:2] + [H2_OPTIONAL] + H2_REQUIRED[2:]
    if doc["h2"] not in (expected_a, expected_b):
        E.append("các mục H2 phải đúng thứ tự: " + " → ".join(expected_b) + f" (mục '{H2_OPTIONAL}' chỉ khi có). Hiện có: " + " → ".join(doc["h2"]))

    g = doc["grammar_h3"]
    if not 3 <= len(g) <= 12:
        W.append(f"phần ngữ pháp có {len(g)} mục; thường 5–10")
    for item in g:
        body = "\n".join(item["body"])
        missing = [lab for lab in ("**Cấu trúc:**", "**Ý nghĩa:**", "**Dùng khi nào:**") if lab not in body]
        if missing:
            W.append(f"dòng {item['line']}: mẫu '{item['heading']}' thiếu {', '.join(missing)} (bỏ qua nếu là mục gộp như kính ngữ)")
        if "##### " not in body:
            W.append(f"dòng {item['line']}: mẫu '{item['heading']}' chưa có câu ví dụ")

    sits = doc["situations"]
    n = len(stage["situations"])
    if [s["no"] for s in sits] != list(range(1, len(sits) + 1)):
        E.append("số thứ tự tình huống phải liên tục từ 1")
    if len(sits) != n:
        E.append(f"có {len(sits)} tình huống, V10 có {n}; phải liệt kê đủ và đúng thứ tự")
    sec = doc["sections"].get("Các tình huống có thể gặp", [])
    marks = [i for i, l in enumerate(sec) if re.match(r"^\*\*\d+\.", l.strip())]
    uids = [s["uid"] for s in stage["situations"]]
    turns_by_uid = {}
    for d in dialogues:
        turns_by_uid.setdefault(d["situation_uid"], []).extend(t["ja"] for t in d["turns"])
    for idx, start in enumerate(marks):
        end = marks[idx + 1] if idx + 1 < len(marks) else len(sec)
        h5 = [l[6:] for l in sec[start:end] if l.startswith("##### ")]
        if not h5:
            W.append(f"tình huống {idx + 1} chưa có câu Nhật")
        if idx < len(uids):
            for ja in h5:
                if not any(norm(ja) in norm(t) for t in turns_by_uid.get(uids[idx], [])):
                    E.append(f"tình huống {idx + 1}: câu không thuộc hội thoại của chính tình huống này: {ja}")
    num = {s["id"]: i for i, s in enumerate(stage["situations"], 1)}
    for i, s in enumerate(stage["situations"], 1):
        for c in s.get("continues_from", []):
            if i - 1 < len(marks):
                start = marks[i - 1]
                end = marks[i] if i < len(marks) else len(sec)
                if f"tình huống {num.get(c)}" not in "\n".join(sec[start:end]):
                    W.append(f"tình huống {i} nối tiếp tình huống {num.get(c)} nhưng bài chưa ghi")

    tk = doc["sections"].get("Tổng kết", [])
    if not any(re.match(r"^\s*[-*] ", l) for l in tk):
        W.append("Tổng kết nên có danh sách ý cốt lõi")
    tk_pairs = [p for p in doc["pairs"] if p["section"] == "Tổng kết"]
    if not 3 <= len(tk_pairs) <= 6:
        W.append(f"Tổng kết có {len(tk_pairs)} câu Nhật; nên 3–5")
    earlier = [norm(p["ja"]) for p in doc["pairs"] if p["section"] != "Tổng kết"]
    for p in tk_pairs:
        if not any(norm(p["ja"]) in e for e in earlier):
            W.append(f"dòng {p['line']}: câu ở Tổng kết chưa xuất hiện trong bài")
    prose = prose_before_summary(text)
    prose_runs = {r for r in JA_RUN.findall(prose) if len(r) >= 3}
    for line in tk:
        if re.match(r"^\s*[-*] ", line):
            for tok in JA_RUN.findall(line):
                covered = max((len(r) for r in prose_runs if r in tok), default=0)
                if tok not in prose and covered * 2 < len(tok):
                    W.append(f"Tổng kết nhắc '{tok}' nhưng phần trên chưa giảng bằng lời (chỉ có trong câu ví dụ hoặc chưa có): "
                             "thêm vào phần ngữ pháp hoặc lời giải thích, hoặc bỏ khỏi Tổng kết")

    vi_by_ja = {}
    for p in doc["pairs"]:
        vi_by_ja.setdefault(norm(p["ja"]), set()).add(norm(p["vi"]).rstrip("."))
    for p in doc["pairs"]:
        if len(vi_by_ja.get(norm(p["ja"]), ())) > 1:
            W.append(f"dòng {p['line']}: cùng một câu Nhật nhưng bản dịch khác nhau trong bài: {p['ja']}")
            vi_by_ja[norm(p["ja"])] = set()
    flagged = set()
    for a in doc["pairs"]:
        for b in doc["pairs"]:
            ja_a, ja_b = norm(a["ja"]), norm(b["ja"])
            if ja_a != ja_b and ja_a in ja_b and norm(a["vi"]).rstrip(".?") not in norm(b["vi"]) and (ja_a, ja_b) not in flagged:
                flagged.add((ja_a, ja_b))
                W.append(f"dòng {a['line']} và {b['line']}: cùng câu Nhật {a['ja']} nhưng bản dịch hai chỗ không khớp nhau")

    body = learner_text(text)
    for rx, why in FORBIDDEN:
        for m in rx.finditer(body):
            E.append(f"dòng {body.count(chr(10), 0, m.start()) + 1}: {why}: '{m.group(0)}'")
    for rx, why in AI_TICS:
        for m in rx.finditer(body):
            W.append(f"dòng {body.count(chr(10), 0, m.start()) + 1}: dấu hiệu văn AI, {why}")
    for m in ABSOLUTE.finditer(body):
        W.append(f"dòng {body.count(chr(10), 0, m.start()) + 1}: câu có thể tuyệt đối hóa ('{m.group(0)}'); kiểm lại điều kiện và ngữ cảnh")
    if body.count("!") > 3:
        W.append(f"có {body.count('!')} dấu chấm than; giọng blog không cần nhiều")

    src_path = folder / "sources.json"
    if not src_path.exists():
        E.append("chưa có sources.json; chạy lệnh trace")
    else:
        src = json.loads(src_path.read_text(encoding="utf-8"))
        if src.get("inputs", {}).get("bai_giang_sha256") != sha256(md_path):
            E.append("bai-giang.md đã đổi sau lần trace; chạy lại trace")
        ex = {norm(e["ja"]): e for e in src.get("examples", [])}
        turns = {(d["situation_uid"], i): t for d in dialogues for i, t in enumerate(d["turns"], 1)}
        for p in doc["pairs"]:
            e = ex.get(norm(p["ja"]))
            if not e:
                E.append(f"dòng {p['line']}: câu chưa có trong sources.json; chạy trace")
                continue
            if e["origin"] == "v11":
                t = turns.get((e["ref"]["situation_uid"], e["ref"]["turn"]))
                if not t or norm(p["ja"]) not in norm(t["ja"]):
                    E.append(f"dòng {p['line']}: câu không còn khớp lượt V11 đã ghi; chạy trace")
            if e["origin"] == "new":
                W.append(f"dòng {p['line']}: câu Nhật viết mới, cần người duyệt: {p['ja']}"
                         + ("" if e.get("origin_note") else " (chưa ghi origin_note)"))
            if e.get("source_vi") is not None and not e.get("vi_note"):
                W.append(f"dòng {p['line']}: bản dịch khác V11/V13 mà chưa ghi vi_note")
        notes = src.get("practical_notes", [])
        if "Lưu ý thực tế" in doc["h2"]:
            if not notes:
                W.append("có mục Lưu ý thực tế nhưng sources.json chưa có practical_notes")
            n_md = len(re.findall(r"^\*\*[^*]+\*\*", "\n".join(doc["sections"].get("Lưu ý thực tế", [])), re.M))
            if notes and n_md != len(notes):
                W.append(f"bài có {n_md} lưu ý thực tế, sources.json ghi {len(notes)}")
        for pn in notes:
            basis = pn.get("basis")
            if basis not in ("general", "official", "organization"):
                E.append(f"lưu ý '{pn.get('point')}': basis phải là general, official hoặc organization")
            if basis in ("official", "organization"):
                if not pn.get("sources"):
                    E.append(f"lưu ý '{pn.get('point')}': basis {basis} nhưng chưa có nguồn")
                for s in pn.get("sources", []):
                    if not (s.get("url") and s.get("checked_on")):
                        E.append(f"lưu ý '{pn.get('point')}': nguồn thiếu url hoặc checked_on")
                    if not s.get("supports_vi"):
                        W.append(f"lưu ý '{pn.get('point')}': nguồn chưa ghi supports_vi (trang xác nhận đúng điều gì)")

    info = f"{code}: {len(doc['pairs'])} cặp câu · {len(g)} mẫu ngữ pháp · {len(sits)}/{n} tình huống"
    return doc, E, W, info


def cmd_check(code):
    _, E, W, info = run_check(code)
    print(info)
    for e in E:
        print(f"LỖI  {e}")
    for w in W:
        print(f"CẢNH BÁO  {w}")
    print("ĐẠT định dạng" if not E else f"CHƯA ĐẠT: {len(E)} lỗi", f"· {len(W)} cảnh báo")
    return 0 if not E else 1


# ---------- trạng thái chạy hàng loạt ----------

def save_status(code, st, state, by, note, owner=None):
    if st is None:
        stage = load_stage(code)
        st = {"code": code, "stage_uid": stage["uid"], "level": stage["level"], "title": stage["title"], "history": []}
    if owner:
        st["owner"] = owner
    st["state"] = state
    st["updated_at"] = now()
    st["skill_sha256"] = sha256(SKILL_MD)
    md = lecture_dir(code) / "bai-giang.md"
    if md.exists():
        st["bai_giang_sha256"] = sha256(md)
    st["next_action"] = NEXT_ACTION[state]
    st.setdefault("history", []).append({"at": st["updated_at"], "state": state, "by": by, "note": note or ""})
    write_json(lecture_dir(code) / "status.json", st)
    return st


def last_writer(st):
    for h in reversed(st.get("history", [])):
        if h["state"] in ("drafting", "drafted"):
            return h["by"]
    return None


def cmd_claim(code, owner, review=False, takeover=False, note=""):
    load_stage(code)
    st = load_status(code)
    if takeover and not note:
        die("Tiếp quản cần --note ghi lý do")
    if st and st["state"] in ("drafting", "in_review") and st.get("owner") != owner and not takeover:
        die(f"{code} đang {st['state']} bởi {st.get('owner')} (cập nhật {st.get('updated_at')}). "
            "Chỉ tiếp quản khi chắc tác nhân cũ đã dừng: thêm --takeover --note '<lý do>'.")
    if review:
        if not st or st["state"] not in ("drafted", "in_review"):
            die(f"{code} chưa ở trạng thái drafted, chưa rà được")
        if last_writer(st) == owner:
            die(f"{owner} là người viết {code}; người rà phải là tác nhân khác")
        save_status(code, st, "in_review", owner, note or "nhận rà", owner=owner)
    else:
        if st and st["state"] in ("approved", "blocked") and not takeover:
            die(f"{code} đang {st['state']}; chỉ mở lại khi chủ dự án yêu cầu (claim --takeover --note '<quyết định>')")
        if st and st["state"] in ("drafted", "in_review") and not takeover:
            die(f"{code} đang {st['state']}; không nhận viết lúc này")
        lecture_dir(code).mkdir(parents=True, exist_ok=True)
        default = "sửa theo review.json" if st and st["state"] == "needs_fix" else "nhận viết"
        save_status(code, st, "drafting", owner, note or default, owner=owner)
    print(f"{code}: {owner} nhận {'rà' if review else 'viết'}")


def review_verdict(code):
    p = lecture_dir(code) / "review.json"
    if not p.exists():
        return None, "chưa có review.json"
    r = json.loads(p.read_text(encoding="utf-8"))
    if r.get("bai_giang_sha256") != sha256(lecture_dir(code) / "bai-giang.md"):
        return None, "review.json không khớp bản bài hiện tại"
    if str(r.get("independence", "")).strip().startswith("cùng"):
        return None, "review chưa độc lập"
    return r.get("verdict"), ""


def cmd_mark(code, state, owner, note=""):
    st = load_status(code)
    if not st:
        die(f"{code} chưa có status.json; chạy claim trước")
    if state == "blocked":
        if not note:
            die("mark blocked cần --note ghi lý do")
        if st["state"] == "approved":
            die(f"{code} đã approved")
        save_status(code, st, "blocked", owner, note, owner=owner)
        print(f"{code}: blocked")
        return
    if st.get("owner") != owner:
        die(f"{code} đang thuộc {st.get('owner')}, không phải {owner}")
    if state == "drafted":
        if st["state"] != "drafting":
            die(f"{code} đang {st['state']}, chỉ mark drafted từ drafting")
        _, E, _, _ = run_check(code)
        if E:
            die(f"{code} còn {len(E)} lỗi check; chưa mark drafted được")
    else:
        if st["state"] != "in_review":
            die(f"{code} đang {st['state']}, chỉ mark {state} từ in_review")
        verdict, why = review_verdict(code)
        if verdict is None:
            die(f"{code}: {why}")
        want = "approved" if verdict == "dat" else "needs_fix"
        if state != want:
            die(f"review.json có verdict {verdict}, phải mark {want}")
    save_status(code, st, state, owner, note)
    src_path = lecture_dir(code) / "sources.json"
    if src_path.exists():
        src = json.loads(src_path.read_text(encoding="utf-8"))
        src["status"] = {"drafted": "draft_self_reviewed", "approved": "reviewed", "needs_fix": "needs_fix"}[state]
        write_json(src_path, src)
    print(f"{code}: {state}")


def cmd_status(level=None):
    table, active = {}, []
    for r in all_topics():
        if level and r["level"] != level:
            continue
        st = load_status(r["display_code"])
        s = st["state"] if st else "chưa làm"
        table.setdefault(r["level"], {}).setdefault(s, 0)
        table[r["level"]][s] += 1
        if st and st["state"] in ("drafting", "in_review", "needs_fix", "blocked"):
            active.append(f"  {r['display_code']} · {s} · {st.get('owner', '')} · {st.get('updated_at', '')}")
    cols = ["chưa làm", *STATES]
    print("| Cấp | " + " | ".join(cols) + " | Tổng |")
    print("|---|" + "---|" * (len(cols) + 1))
    for lv in LEVELS:
        if lv in table:
            print(f"| {lv} | " + " | ".join(str(table[lv].get(c, 0)) for c in cols) + f" | {sum(table[lv].values())} |")
    if active:
        print("\nĐang dở hoặc cần sửa:")
        print("\n".join(active))


def cmd_queue(level, n):
    out = []
    for r in all_topics():
        if level and r["level"] != level:
            continue
        st = load_status(r["display_code"])
        if not st and (lecture_dir(r["display_code"]) / "bai-giang.md").exists():
            out.append(f"{r['display_code']} · {r['level']} · có bài, cần adopt · {r['title']}")
        elif not st or st["state"] == "needs_fix":
            out.append(f"{r['display_code']} · {r['level']} · {'cần sửa' if st else 'mới'} · {r['title']}")
    for line in out[: n or len(out)]:
        print(line)
    print(f"({len(out)} chủ đề chờ viết hoặc sửa{' ở cấp ' + level if level else ''})")


def fix_rounds(st):
    return sum(1 for h in st.get("history", []) if h["state"] == "needs_fix")


def cmd_adopt(code, note=""):
    """Đưa một bài có sẵn (pilot, phiên cũ) chưa có status.json vào luồng, ở trạng thái needs_fix."""
    load_stage(code)
    folder = lecture_dir(code)
    if not (folder / "bai-giang.md").exists():
        die(f"{code}: chưa có bai-giang.md trong {rel(folder)}")
    if load_status(code):
        die(f"{code} đã có status.json")
    save_status(code, None, "needs_fix", "root", note or "nhập bài có sẵn; sửa theo review.json và quy tắc skill hiện hành",
                owner="root")
    print(f"{code}: needs_fix (nhập từ {rel(folder)})")


def held(st, stale_hours):
    """Chủ đề đang có người giữ; trả về (đang giữ, đã quá hạn)."""
    if not st or st["state"] not in ("drafting", "in_review"):
        return False, False
    try:
        t = datetime.datetime.fromisoformat(st["updated_at"])
        age = (datetime.datetime.now(t.tzinfo) - t).total_seconds() / 3600
    except (KeyError, ValueError):
        age = 0
    return True, age > stale_hours


def cmd_plan(writes_per_level, stale_hours=6, level=None):
    """Danh sách việc kế tiếp cho root: sửa → rà → viết mới, cân giữa các cấp."""
    fixes, reviews, escalate, stale, adopt, new = [], [], [], [], [], {lv: [] for lv in LEVELS}
    for r in all_topics():
        if level and r["level"] != level:
            continue
        code = r["display_code"]
        st = load_status(code)
        is_held, is_stale = held(st, stale_hours)
        if is_held:
            if is_stale:
                stale.append(f"{code} · {st['state']} · {st.get('owner')} · cập nhật {st.get('updated_at')}")
            continue
        if not st and (lecture_dir(code) / "bai-giang.md").exists():
            adopt.append(code)
        elif not st:
            new[r["level"]].append(code)
        elif st["state"] == "needs_fix":
            if fix_rounds(st) > MAX_FIX_ROUNDS:
                escalate.append(f"{code} · đã {fix_rounds(st)} lần needs_fix")
            else:
                fixes.append(f"{code} · {r['level']} · lần sửa {fix_rounds(st)}")
        elif st["state"] == "drafted":
            reviews.append(f"{code} · {r['level']} · người viết {last_writer(st)}")
    if adopt:
        print("## Có bài nhưng chưa có status.json: chạy adopt trước")
        print("lecture.py adopt " + " ".join(adopt) + "\n")
    print("## Sửa (làm trước)")
    print("\n".join(fixes) or "(không có)")
    print("\n## Rà (người rà phải khác người viết)")
    print("\n".join(reviews) or "(không có)")
    print(f"\n## Viết mới (tối đa {writes_per_level} mỗi cấp)")
    for lv in LEVELS:
        if new[lv]:
            print(f"{lv}: " + ", ".join(new[lv][:writes_per_level]) + f"  (còn {len(new[lv])} chưa làm)")
    if escalate:
        print("\n## Cần root xem: sửa quá số lần cho phép, không giao tiếp, mark blocked nếu chưa rõ hướng")
        print("\n".join(escalate))
    if stale:
        print(f"\n## Đang giữ quá {stale_hours} giờ: kiểm tác nhân cũ đã dừng chưa trước khi tiếp quản")
        print("\n".join(stale))


def cmd_metrics(last, max_avg, max_repeat):
    """Tỷ lệ lệch của các lượt rà gần nhất theo cấp; báo DỪNG khi vượt ngưỡng."""
    by_level = {lv: [] for lv in LEVELS}
    for r in all_topics():
        p = lecture_dir(r["display_code"]) / "review.json"
        if p.exists():
            rv = json.loads(p.read_text(encoding="utf-8"))
            if str(rv.get("independence", "")).startswith("cùng"):
                continue
            by_level[r["level"]].append((p.stat().st_mtime, r["display_code"], rv))
    qname = {1: "bám chủ đề", 2: "mẫu ngữ pháp", 3: "lưu ý thực tế", 4: "mô tả tình huống", 5: "tổng kết, nhất quán"}
    stop = False
    for lv in LEVELS:
        items = sorted(by_level[lv])[-last:]
        if not items:
            continue
        lech = [sum(1 for f in rv["findings"] if f["severity"] == "lech") for _, _, rv in items]
        per_q = {}
        for _, code, rv in items:
            for q in {f["question"] for f in rv["findings"] if f["severity"] == "lech"}:
                per_q.setdefault(q, []).append(code)
        avg = sum(lech) / len(items)
        flags = []
        if len(items) >= 3 and avg > max_avg:
            flags.append(f"trung bình {avg:.1f} lệch/bài > {max_avg}")
        for q, codes in per_q.items():
            if len(codes) >= max_repeat:
                flags.append(f"lỗi '{qname[q]}' lặp ở {len(codes)} bài: {', '.join(codes)}")
        print(f"{lv}: {len(items)} lượt rà gần nhất · {sum(lech)} lệch · trung bình {avg:.1f}/bài · "
              f"đạt {sum(1 for _, _, rv in items if rv['verdict'] == 'dat')}/{len(items)}")
        for f in flags:
            print(f"  DỪNG ĐỀ XUẤT: {f}")
        stop = stop or bool(flags)
    print("Kết luận: " + ("vượt ngưỡng, dừng giao việc mới và báo chủ dự án" if stop else "trong ngưỡng"))
    return 3 if stop else 0


# ---------- preview ----------

CSS = """
:root{--ink:#1f2328;--muted:#5d6670;--line:#e5e7eb;--accent:#b4532a;--bg:#faf8f5}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 -apple-system,"Segoe UI",Roboto,"Noto Sans",sans-serif}
header{position:sticky;top:0;background:#fff;border-bottom:1px solid var(--line);padding:10px 16px;display:flex;gap:8px;flex-wrap:wrap;align-items:center;z-index:2;max-height:40vh;overflow:auto}
header strong{margin-right:8px}
header button{border:1px solid var(--line);background:#fff;border-radius:999px;padding:6px 14px;cursor:pointer;font:inherit;font-size:14px}
header button.on{background:var(--ink);color:#fff;border-color:var(--ink)}
main{max-width:760px;margin:0 auto;padding:24px 18px 80px}
article{display:none}article.on{display:block}
.meta{color:var(--muted);font-size:13px;margin-bottom:4px}
h1{font-size:28px;line-height:1.3;margin:8px 0 16px}
h2{font-size:21px;margin:40px 0 12px;padding-top:12px;border-top:1px solid var(--line)}
h3{font-size:17px;margin:28px 0 8px;color:var(--accent)}
h5{font-family:"Hiragino Sans","Yu Gothic","Noto Sans JP",sans-serif;font-size:19px;font-weight:600;margin:18px 0 0;line-height:1.6}
h6{font-size:15px;font-weight:400;color:var(--muted);margin:2px 0 14px}
ul{padding-left:22px}li{margin:4px 0}
"""

JS = """
const bs=[...document.querySelectorAll('header button')],as=[...document.querySelectorAll('article')];
function show(i){bs.forEach((b,j)=>b.classList.toggle('on',i===j));as.forEach((a,j)=>a.classList.toggle('on',i===j));scrollTo(0,0)}
bs.forEach((b,i)=>b.onclick=()=>show(i));show(0);
"""


def cmd_preview(codes, level=None):
    try:
        from markdown_it import MarkdownIt
    except ImportError:
        die("Cần gói markdown-it-py: py -m pip install markdown-it-py")
    if level:
        codes = [r["display_code"] for r in all_topics()
                 if r["level"] == level and (lecture_dir(r["display_code"]) / "bai-giang.md").exists()]
        if not codes:
            die(f"Chưa có bài nào ở cấp {level}")
    mdit = MarkdownIt("commonmark")
    buttons, articles = [], []
    for code in codes:
        stage = load_stage(code)
        md = lecture_dir(code) / "bai-giang.md"
        if not md.exists():
            die(f"Chưa có {rel(md)}")
        st = load_status(code)
        state = st["state"] if st else ""
        tag = f" · {html.escape(state)}" if state else ""
        buttons.append(f"<button>{html.escape(code)}{tag}</button>")
        articles.append(f"<article><div class='meta'>{html.escape(code)} · {html.escape(stage['level'])} · "
                        f"{html.escape(stage.get('track', ''))}{tag}</div>"
                        f"{mdit.render(md.read_text(encoding='utf-8'))}</article>")
    title = f"Bài giảng chủ đề · {level}" if level else "Bài giảng chủ đề · preview"
    page = ("<!DOCTYPE html><html lang='vi'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{html.escape(title)}</title><style>{CSS}</style></head><body>"
            f"<header><strong>{html.escape(title)}</strong>{''.join(buttons)}</header>"
            f"<main>{''.join(articles)}</main><script>{JS}</script></body></html>")
    out = BASE / (f"PREVIEW_{level}.html" if level else "PREVIEW.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"Đã dựng {rel(out)} ({len(codes)} bài)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("brief", "trace", "check"):
        sub.add_parser(name).add_argument("code")
    p = sub.add_parser("preview")
    p.add_argument("codes", nargs="*")
    p.add_argument("--level", choices=LEVELS)
    p = sub.add_parser("status")
    p.add_argument("--level", choices=LEVELS)
    p = sub.add_parser("queue")
    p.add_argument("--level", choices=LEVELS)
    p.add_argument("--next", type=int, default=0)
    p = sub.add_parser("claim")
    p.add_argument("code")
    p.add_argument("--owner", required=True)
    p.add_argument("--review", action="store_true")
    p.add_argument("--takeover", action="store_true")
    p.add_argument("--note", default="")
    p = sub.add_parser("mark")
    p.add_argument("code")
    p.add_argument("state", choices=("drafted", "approved", "needs_fix", "blocked"))
    p.add_argument("--owner", required=True)
    p.add_argument("--note", default="")
    p = sub.add_parser("adopt")
    p.add_argument("codes", nargs="+")
    p.add_argument("--note", default="")
    p = sub.add_parser("plan")
    p.add_argument("--writes", type=int, default=2, help="số chủ đề mới mỗi cấp")
    p.add_argument("--stale-hours", type=float, default=6)
    p.add_argument("--level", choices=LEVELS)
    p = sub.add_parser("metrics")
    p.add_argument("--last", type=int, default=6)
    p.add_argument("--max-avg", type=float, default=2.5)
    p.add_argument("--max-repeat", type=int, default=4)
    a = ap.parse_args()
    if a.cmd == "adopt":
        for c in a.codes:
            cmd_adopt(c, a.note)
        return
    if a.cmd == "plan":
        cmd_plan(a.writes, a.stale_hours, a.level)
        return
    if a.cmd == "metrics":
        sys.exit(cmd_metrics(a.last, a.max_avg, a.max_repeat))
    if a.cmd == "brief":
        cmd_brief(a.code)
    elif a.cmd == "trace":
        cmd_trace(a.code)
    elif a.cmd == "check":
        sys.exit(cmd_check(a.code))
    elif a.cmd == "preview":
        if not a.codes and not a.level:
            die("Cho danh sách mã hoặc --level")
        cmd_preview(a.codes, a.level)
    elif a.cmd == "status":
        cmd_status(a.level)
    elif a.cmd == "queue":
        cmd_queue(a.level, a.next)
    elif a.cmd == "claim":
        cmd_claim(a.code, a.owner, a.review, a.takeover, a.note)
    else:
        cmd_mark(a.code, a.state, a.owner, a.note)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.exit(0)
