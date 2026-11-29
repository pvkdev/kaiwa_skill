#!/usr/bin/env python3
"""Công cụ cho skill kaiwa-topic-lecture.

Từ gốc repo:
  py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py brief T-002
  py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py trace T-002
  py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py check T-002
  py -X utf8 .agents/skills/kaiwa-topic-lecture/scripts/lecture.py preview T-002 S-011 H-020

Thư mục bài mặc định: kaiwa_skill/planning/topic_lecture/pilot/<mã>/.
Đặt biến môi trường KAIWA_LECTURE_DIR để trỏ sang thư mục khác.
Script chỉ kiểm định dạng và truy vết, không nghiệm thu tiếng Nhật.
"""
import argparse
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
OUT = Path(os.environ.get("KAIWA_LECTURE_DIR") or PLAN / "topic_lecture" / "pilot")
SKILL = "kaiwa-topic-lecture"

H2_REQUIRED = ["Tổng quan chủ đề", "Mẫu ngữ pháp cần nắm", "Các tình huống có thể gặp", "Tổng kết"]
H2_OPTIONAL = "Lưu ý thực tế"
JA = re.compile(r"[぀-ヿ一-鿿]")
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
]


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(2)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def rel(path):
    return Path(path).resolve().relative_to(ROOT).as_posix()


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
    return OUT / code


# ---------- brief ----------

def cmd_brief(code):
    stage = load_stage(code)
    _, dialogues = load_v11(code)
    _, shadow = load_v13(code)
    by_uid = {d["situation_uid"]: d for d in dialogues}
    print(f"# {code} · {stage['level']} · {stage.get('track', '')} · {stage['title']}")
    print(f"Cụm: {stage.get('cluster_title', '')}")
    print(f"Mục tiêu: {stage.get('objective', '')}")
    for k in stage.get("knowledge_focus") or []:
        print(f"- {k}")
    if stage.get("coverage_note"):
        print(f"coverage_note: {stage['coverage_note']}")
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
        for t in d["turns"]:
            print(f"   [{roles.get(t['speaker_id'], t['speaker_id'])}] {t['ja']}")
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
    pending = None  # (ja, line_no)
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
    """Bỏ khối code để quét từ cấm."""
    return re.sub(r"```.*?```", "", text, flags=re.S)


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
    src_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Đã ghi {rel(src_path)}: {len(examples)} câu · " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    for e in examples:
        if e["origin"] == "new" and not e.get("origin_note"):
            print(f"  câu mới chưa ghi lý do: {e['ja']}")
        if e.get("source_vi") is not None and not e.get("vi_note"):
            print(f"  bản dịch khác nguồn, cần vi_note: {e['ja']}")


# ---------- check ----------

def cmd_check(code):
    stage = load_stage(code)
    _, dialogues = load_v11(code)
    folder = lecture_dir(code)
    md_path = folder / "bai-giang.md"
    if not md_path.exists():
        die(f"Chưa có {rel(md_path)}")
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
    for idx, start in enumerate(marks):
        end = marks[idx + 1] if idx + 1 < len(marks) else len(sec)
        block = sec[start:end]
        if not any(l.startswith("##### ") for l in block):
            W.append(f"tình huống {sits[idx]['no'] if idx < len(sits) else '?'} chưa có câu Nhật")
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

    body = learner_text(text)
    for rx, why in FORBIDDEN:
        for m in rx.finditer(body):
            line_no = body.count("\n", 0, m.start()) + 1
            E.append(f"dòng {line_no}: {why}: '{m.group(0)}'")
    for rx, why in AI_TICS:
        for m in rx.finditer(body):
            line_no = body.count("\n", 0, m.start()) + 1
            W.append(f"dòng {line_no}: dấu hiệu văn AI, {why}")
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
        if "Lưu ý thực tế" in doc["h2"] and not src.get("practical_notes"):
            W.append("có mục Lưu ý thực tế nhưng sources.json chưa có practical_notes")

    print(f"{code}: {len(doc['pairs'])} cặp câu · {len(g)} mẫu ngữ pháp · {len(sits)}/{n} tình huống")
    for e in E:
        print(f"LỖI  {e}")
    for w in W:
        print(f"CẢNH BÁO  {w}")
    print("ĐẠT định dạng" if not E else f"CHƯA ĐẠT: {len(E)} lỗi", f"· {len(W)} cảnh báo")
    return 0 if not E else 1


# ---------- preview ----------

CSS = """
:root{--ink:#1f2328;--muted:#5d6670;--line:#e5e7eb;--accent:#b4532a;--bg:#faf8f5}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 -apple-system,"Segoe UI",Roboto,"Noto Sans",sans-serif}
header{position:sticky;top:0;background:#fff;border-bottom:1px solid var(--line);padding:10px 16px;display:flex;gap:8px;flex-wrap:wrap;align-items:center;z-index:2}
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


def cmd_preview(codes):
    try:
        from markdown_it import MarkdownIt
    except ImportError:
        die("Cần gói markdown-it-py: py -m pip install markdown-it-py")
    mdit = MarkdownIt("commonmark")
    buttons, articles = [], []
    for code in codes:
        stage = load_stage(code)
        md = lecture_dir(code) / "bai-giang.md"
        if not md.exists():
            die(f"Chưa có {rel(md)}")
        buttons.append(f"<button>{html.escape(code)} · {html.escape(stage['level'])}</button>")
        articles.append(f"<article><div class='meta'>{html.escape(code)} · {html.escape(stage['level'])} · "
                        f"{html.escape(stage.get('track', ''))}</div>{mdit.render(md.read_text(encoding='utf-8'))}</article>")
    page = ("<!DOCTYPE html><html lang='vi'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>Bài giảng chủ đề · preview</title><style>{CSS}</style></head><body>"
            f"<header><strong>Bài giảng chủ đề</strong>{''.join(buttons)}</header>"
            f"<main>{''.join(articles)}</main><script>{JS}</script></body></html>")
    out = OUT / "PREVIEW.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"Đã dựng {rel(out)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("brief", "trace", "check"):
        sub.add_parser(name).add_argument("code")
    sub.add_parser("preview").add_argument("codes", nargs="+")
    a = ap.parse_args()
    if a.cmd == "brief":
        cmd_brief(a.code)
    elif a.cmd == "trace":
        cmd_trace(a.code)
    elif a.cmd == "check":
        sys.exit(cmd_check(a.code))
    else:
        cmd_preview(a.codes)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.exit(0)
