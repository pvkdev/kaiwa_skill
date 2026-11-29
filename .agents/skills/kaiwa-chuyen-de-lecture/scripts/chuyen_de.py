#!/usr/bin/env python3
"""Công cụ cho skill kaiwa-chuyen-de-lecture.

Từ gốc repo:
  py -X utf8 .agents/skills/kaiwa-chuyen-de-lecture/scripts/chuyen_de.py brief sj-so-03
  py -X utf8 .agents/skills/kaiwa-chuyen-de-lecture/scripts/chuyen_de.py trace sj-so-03
  py -X utf8 .agents/skills/kaiwa-chuyen-de-lecture/scripts/chuyen_de.py check sj-so-03
  py -X utf8 .agents/skills/kaiwa-chuyen-de-lecture/scripts/chuyen_de.py preview sj-so-01 sj-so-03

Thư mục bài mặc định: kaiwa_skill/planning/specialty_lecture/pilot/<mã>/.
Đặt KAIWA_SPECIALTY_DIR để trỏ sang thư mục khác.
Script chỉ kiểm định dạng và truy vết nguyên văn, không nghiệm thu tiếng Nhật hay chất lượng giảng.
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
STAGES = PLAN / "v10" / "stages"
OUT = Path(os.environ.get("KAIWA_SPECIALTY_DIR") or PLAN / "specialty_lecture" / "pilot")
SKILL = "kaiwa-chuyen-de-lecture"

H2_FIRST = "Tổng quan"
H2_COMPARE = "Phân biệt các cách nói dễ nhầm"
H2_LAST = "Tổng kết"
JA = re.compile(r"[぀-ヿ一-鿿]")
JA_RUN = re.compile(r"[぀-ヿ一-鿿]{2,}")
KANA = re.compile(r"[぀-ヿ]")
LABEL = re.compile(r"^([^:：]{1,24})[:：]\s+(.*)$")

FORBIDDEN = [
    (re.compile(r"chặng", re.I), "từ 'chặng'"),
    (re.compile(r"\bsj-(so|trung|thuong)-\d+", re.I), "mã chuyên đề"),
    (re.compile(r"\b[STH]-\d{3}\b"), "mã chủ đề"),
    (re.compile(r"\bB\d{2}\b"), "mã sách"),
    (re.compile(r"\bV1[0-9]\b"), "nhãn phiên bản"),
    (re.compile(r"Luyện thêm|NotebookLM|kịch bản", re.I), "mục hoặc từ không thuộc bài giảng chuyên đề"),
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
ABSOLUTE = re.compile(r"luôn là|luôn dùng|luôn phải|luôn luôn|duy nhất|lúc nào cũng|bao giờ cũng|không bao giờ|"
                      r"chỉ có thể|bắt buộc phải", re.I)
META = [
    (re.compile(r"(ví dụ|đoạn|câu)( thứ \w+)? (dưới đây|ở trên|bên dưới|phía trên|phía dưới)|(ví dụ|đoạn) (đầu|thứ hai|thứ nhất)|"
                r"câu mẫu|chưa có ví dụ|không có ví dụ|trong cả hai đoạn|hai đoạn dưới", re.I),
     "lời giảng đang nói về ví dụ hay dữ liệu thay vì về cách nói"),
    (re.compile(r"\bsách\b|\bnguồn\b|\bUnit\b|Listen & Speak|\bMEMO\b", re.I), "nhắc tới sách hay nguồn trong chữ người học đọc"),
]
JA_LONG = re.compile(r"[\u3040-\u30fa\u30fc-\u30ff\u4e00-\u9fff][\u3040-\u30fa\u30fc-\u30ff\u4e00-\u9fff、]{7,}")
UPCOMING = re.compile(r"(chủ đề|bài) (sắp tới|tiếp theo|phía sau|sau đây)|sắp gặp", re.I)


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


def norm(s):
    return re.sub(r"\s+", "", s or "").replace("*", "")


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def load_stage(key):
    for line in V10.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            if row.get("key") == key:
                if row.get("stage_kind") != "speak_japanese":
                    die(f"{key} không phải chặng chuyên đề")
                return row
    die(f"Không thấy {key} trong {rel(V10)}")


def items_of(stage):
    out = []
    for s in stage["sections"]:
        for it in s["items"]:
            out.append({**it, "category": s["category"], "section_title_vi": s.get("title_vi", "")})
    return out


def source_blocks(key):
    """Tách source_raw.md thành từng khối nguồn theo mục, theo đúng thứ tự mục của V10."""
    path = STAGES / key / "source_raw.md"
    if not path.exists():
        die(f"Chưa có {rel(path)}")
    lines = path.read_text(encoding="utf-8").splitlines()
    starts = []
    for i, l in enumerate(lines):
        if l.startswith("## "):
            nxt = next((x for x in lines[i + 1:i + 4] if x.strip()), "")
            if "· Dòng" in nxt:
                starts.append(i)
    blocks = []
    for n, s in enumerate(starts):
        e = starts[n + 1] if n + 1 < len(starts) else len(lines)
        blocks.append({"title": lines[s][3:].strip(), "text": "\n".join(lines[s:e])})
    return path, blocks


def lecture_dir(key):
    return OUT / key


# ---------- brief ----------

def cmd_brief(key):
    stage = load_stage(key)
    items = items_of(stage)
    path, blocks = source_blocks(key)
    print(f"# {key} · {stage['level']} · {stage['title_vi']}")
    print(f"Mục tiêu: {stage.get('objective_vi', '')}")
    print(f"Lý do tải: {stage.get('load_reason_vi', '')}")
    print("(Lý do đặt chặng và các tình huống áp dụng chỉ để tham khảo, không đưa vào bài.)")
    print(f"Nguồn nguyên văn: {rel(path)}")
    print(f"Bản Việt hóa cũ (để hiểu ý, không chép cấu trúc): {rel(STAGES / key / 'lesson.md')}")
    if len(blocks) != len(items):
        print(f"CẢNH BÁO: {len(items)} mục nhưng {len(blocks)} khối nguồn; đối chiếu theo tiêu đề")
    for i, it in enumerate(items, 1):
        print(f"\n## Mục {i} · {it['category']} · {it['key']} · {it['title_vi']}")
        print(f"   Tóm tắt V10: {it.get('summary_vi', '')}")
        print(f"   Ghi chú tuyển bài (phải tôn trọng): {it.get('reading_note_vi', '')}")
        for sp in it.get("source_spans", []):
            print(f"   Sách: {sp.get('book_title')} · {sp.get('path')} dòng {sp.get('start_line')}–{sp.get('end_line')}")
        if i - 1 < len(blocks):
            print(f"   Khối nguồn: '{blocks[i - 1]['title']}'")


# ---------- parse ----------

def parse(text):
    doc = {"h1": [], "h2": [], "pairs": [], "errors": [], "warnings": [], "sections": {}, "h3": {}, "opening": "",
           "prose": []}
    h2 = h3 = None
    pending = None
    group = 0
    for no, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        s = line.strip()
        if h2 and not re.match(r"^#{1,3} ", line):
            doc["sections"][h2].append(line)
        if pending and s and not s.startswith("###### "):
            doc["errors"].append(f"dòng {pending[1]}: câu Nhật H5 không có bản dịch H6 ngay sau")
            pending = None
        if s and not s.startswith("#"):
            group += 1
            doc["prose"].append((no, s))
        if s.startswith(">"):
            doc["errors"].append(f"dòng {no}: không dùng blockquote")
        if "<!--" in s:
            doc["errors"].append(f"dòng {no}: không chèn chú thích HTML vào bài")
        if line.startswith("###### "):
            vi = line[7:].strip()
            if not pending:
                doc["errors"].append(f"dòng {no}: H6 không đứng sau một câu Nhật H5")
                continue
            if not vi.startswith("→ "):
                doc["errors"].append(f"dòng {no}: bản dịch H6 phải mở đầu bằng '→ '")
            body = vi[2:].strip() if vi.startswith("→ ") else vi
            m = LABEL.match(body)
            speaker, vi_text = (m.group(1), m.group(2)) if m and not JA.search(m.group(1)) else ("", body)
            if KANA.search(vi_text):
                doc["warnings"].append(f"dòng {no}: bản dịch có chữ kana")
            doc["pairs"].append({"ja": pending[0], "vi": vi_text, "speaker": speaker, "line": pending[1],
                                 "h2": h2 or "", "h3": h3 or "", "group": group})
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
            lv, title = len(m.group(1)), m.group(2).strip()
            if lv == 1:
                doc["h1"].append(title)
            elif lv == 2:
                h2, h3 = title, None
                group += 1
                doc["h2"].append(title)
                doc["sections"].setdefault(title, [])
                doc["h3"].setdefault(title, [])
            else:
                h3 = title
                group += 1
                if h2:
                    doc["h3"][h2].append(title)
            continue
        if h2 is None and doc["h1"] and s:
            doc["opening"] += s + " "
    if pending:
        doc["errors"].append(f"dòng {pending[1]}: câu Nhật H5 không có bản dịch H6 ngay sau")
    return doc


def _jkey(s):
    s = norm(s).replace("～", "〜").replace("~", "〜").replace("・", "／").replace("/", "／")
    return s.strip("。？?！!、")


def match_item(h2_title, items):
    """Khớp tiêu đề H2 với cách nói: ưu tiên khớp đúng, rồi tới tên dài nhất nằm trong tiêu đề."""
    t = _jkey(h2_title.split(":")[0])
    names = [_jkey(it["title_vi"].split("—")[0]) for it in items]
    for i, n in enumerate(names):
        if n and n == t:
            return i
    cands = [(len(n), i) for i, n in enumerate(names) if n and n in t]
    if cands:
        return max(cands)[1]
    cands = [(len(n), i) for i, n in enumerate(names) if n and t and t in n]
    return min(cands)[1] if cands else None


def find_in_blocks(pair, blocks):
    ja, vi = norm(pair["ja"]), norm(pair["vi"]).rstrip(".")
    hits = [i for i, b in enumerate(blocks) if ja and ja in norm(b["text"])]
    vi_ok = {i: (vi in norm(blocks[i]["text"])) for i in hits}
    return hits, vi_ok


# ---------- trace ----------

def cmd_trace(key):
    stage = load_stage(key)
    items = items_of(stage)
    src_path, blocks = source_blocks(key)
    folder = lecture_dir(key)
    md = folder / "bai-giang.md"
    if not md.exists():
        die(f"Chưa có {rel(md)}")
    doc = parse(md.read_text(encoding="utf-8"))
    sp = folder / "sources.json"
    old = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else {}
    old_ex = {norm(e["ja"]): e for e in old.get("examples", [])}
    examples, seen = [], set()
    for p in doc["pairs"]:
        k = norm(p["ja"])
        if k in seen:
            continue
        seen.add(k)
        hits, vi_ok = find_in_blocks(p, blocks)
        prev = old_ex.get(k, {})
        e = {"ja": p["ja"], "vi": p["vi"], "section": p["h2"]}
        if hits:
            b = hits[0]
            e.update(origin="book", item_key=items[b]["key"] if b < len(items) else None,
                     vi_note=prev.get("vi_note", "giữ nguyên") if vi_ok[b] else prev.get("vi_note", ""))
            if not vi_ok[b]:
                e["vi_differs"] = True
        else:
            e.update(origin="new", origin_note=prev.get("origin_note", ""))
        examples.append(e)
    data = {
        "key": key, "stage_uid": stage["uid"], "title": stage["title_vi"], "level": stage["level"], "skill": SKILL,
        "status": old.get("status", "draft"),
        "inputs": {"source_raw": rel(src_path), "source_raw_sha256": sha256(src_path),
                   "bai_giang_sha256": sha256(md)},
        "item_order": old.get("item_order") or [it["key"] for it in items],
        "examples": examples,
        "notes": old.get("notes", []),
    }
    write_json(sp, data)
    n_new = sum(1 for e in examples if e["origin"] == "new")
    print(f"Đã ghi {rel(sp)}: {len(examples)} câu · book {len(examples) - n_new} · new {n_new}")


# ---------- check ----------

def run_check(key):
    stage = load_stage(key)
    items = items_of(stage)
    _, blocks = source_blocks(key)
    folder = lecture_dir(key)
    md = folder / "bai-giang.md"
    if not md.exists():
        return [f"chưa có {rel(md)}"], [], key
    text = md.read_text(encoding="utf-8")
    doc = parse(text)
    E, W = doc["errors"], doc["warnings"]

    if len(doc["h1"]) != 1:
        E.append("bài phải có đúng một tiêu đề H1")
    elif doc["h1"][0] != stage["title_vi"]:
        W.append(f"H1 khác tên chuyên đề V10: '{stage['title_vi']}'")
    if not doc["opening"].strip():
        W.append("thiếu đoạn mở đầu")

    h2 = doc["h2"]
    if not h2 or h2[0] != H2_FIRST:
        E.append(f"mục H2 đầu tiên phải là '{H2_FIRST}'")
    if not h2 or h2[-1] != H2_LAST:
        E.append(f"mục H2 cuối phải là '{H2_LAST}'")
    middle = [t for t in h2[1:-1] if t != H2_COMPARE]
    if H2_COMPARE in h2 and h2.index(H2_COMPARE) != len(h2) - 2:
        E.append(f"'{H2_COMPARE}' (nếu có) phải đứng ngay trước '{H2_LAST}'")
    mapped = {}
    for t in middle:
        i = match_item(t, items)
        if i is None:
            E.append(f"mục H2 '{t}' không khớp cách nói nào của chuyên đề")
        elif i in mapped.values():
            E.append(f"mục H2 '{t}' trùng cách nói với mục khác")
        else:
            mapped[t] = i
    missing = [it["title_vi"] for i, it in enumerate(items) if i not in mapped.values()]
    if missing:
        E.append("thiếu mục cho cách nói: " + ", ".join(missing))
    order = [mapped[t] for t in middle if t in mapped]
    if order != sorted(order):
        sp0 = folder / "sources.json"
        declared = json.loads(sp0.read_text(encoding="utf-8")).get("item_order") if sp0.exists() else None
        if declared != [items[i]["key"] for i in order]:
            W.append("thứ tự cách nói khác V10; được phép nếu giúp mạch rõ hơn: sửa item_order trong sources.json "
                     "cho khớp bài và ghi lý do trong notes")

    for t in middle:
        body = "\n".join(doc["sections"].get(t, []))
        for lab in ("**Ý nghĩa:**", "**Dùng khi nào:**"):
            if lab not in body:
                E.append(f"mục '{t}' thiếu {lab}")
        if "**Sắc thái:**" not in body:
            W.append(f"mục '{t}' chưa có **Sắc thái:**")
        if t in mapped and items[mapped[t]]["category"] in ("patterns", "keigo") and "**Cấu trúc:**" not in body:
            W.append(f"mục '{t}' là mẫu câu hoặc kính ngữ, nên có **Cấu trúc:**")
        if doc["h3"].get(t) != ["Ví dụ"]:
            E.append(f"mục '{t}' phải có đúng một mục con '### Ví dụ'")
        ex = [p for p in doc["pairs"] if p["h2"] == t]
        if not ex:
            E.append(f"mục '{t}' chưa có câu ví dụ")
        groups = {}
        for p in ex:
            groups.setdefault(p["group"], []).append(p)
        for g in groups.values():
            if len(g) > 1 and any(not p["speaker"] for p in g):
                W.append(f"dòng {g[0]['line']}: đoạn hội thoại nhiều lượt nên ghi vai ở đầu mọi H6 (→ A: …)")
        n_groups = len(groups)
        if n_groups > 2:
            W.append(f"mục '{t}' có {n_groups} đoạn ví dụ; bài giảng chỉ cần 1–2 đoạn")
            if t in mapped:
                b = mapped[t]
                if b < len(blocks) and norm(p["ja"]) not in norm(blocks[b]["text"]):
                    E.append(f"dòng {p['line']}: câu không có nguyên văn trong nguồn của chính cách nói này: {p['ja']}")

    for p in doc["pairs"]:
        hits, vi_ok = find_in_blocks(p, blocks)
        if not hits:
            E.append(f"dòng {p['line']}: câu Nhật không có nguyên văn trong nguồn: {p['ja']}")
        elif not any(vi_ok.values()):
            W.append(f"dòng {p['line']}: bản dịch khác bản Việt của nguồn; giữ nguyên hoặc ghi vi_note: {p['vi']}")

    tk = doc["sections"].get(H2_LAST, [])
    if not any(re.match(r"^\s*[-*] ", l) for l in tk):
        W.append("Tổng kết nên có danh sách ý cốt lõi")
    tk_pairs = [p for p in doc["pairs"] if p["h2"] == H2_LAST]
    if not 3 <= len(tk_pairs) <= 6:
        W.append(f"Tổng kết có {len(tk_pairs)} câu Nhật; nên 3–5")
    earlier = [norm(p["ja"]) for p in doc["pairs"] if p["h2"] != H2_LAST]
    for p in tk_pairs:
        if not any(norm(p["ja"]) in e for e in earlier):
            W.append(f"dòng {p['line']}: câu ở Tổng kết chưa xuất hiện trong các mục Ví dụ")
    head = text.split("\n## " + H2_LAST)[0]
    prose = "\n".join(l for l in head.splitlines() if not l.startswith("##### ") and not l.startswith("###### "))
    runs = {r for r in JA_RUN.findall(prose) if len(r) >= 3}
    for l in tk:
        if re.match(r"^\s*[-*] ", l):
            for tok in JA_RUN.findall(l):
                cov = max((len(r) for r in runs if r in tok), default=0)
                if tok not in prose and cov * 2 < len(tok):
                    W.append(f"Tổng kết nhắc '{tok}' nhưng phần trên chưa giảng bằng lời")

    vi_by = {}
    for p in doc["pairs"]:
        vi_by.setdefault(norm(p["ja"]), set()).add(norm(p["vi"]).rstrip("."))
    for k, v in vi_by.items():
        if len(v) > 1:
            W.append(f"cùng một câu Nhật nhưng bản dịch khác nhau trong bài: {k}")

    for rx, why in FORBIDDEN:
        for m in rx.finditer(text):
            E.append(f"dòng {text.count(chr(10), 0, m.start()) + 1}: {why}: '{m.group(0)}'")
    for rx, why in AI_TICS:
        for m in rx.finditer(text):
            W.append(f"dòng {text.count(chr(10), 0, m.start()) + 1}: dấu hiệu văn AI, {why}")
    strip_p = lambda x: re.sub(r"[、。「」『』？！?!]", "", norm(x))
    all_src = strip_p("\n".join(b["text"] for b in blocks))
    for no, s in doc["prose"]:
        for m in ABSOLUTE.finditer(s):
            W.append(f"dòng {no}: câu có thể tuyệt đối hóa ('{m.group(0)}')")
        for rx, why in META:
            for m in rx.finditer(s):
                W.append(f"dòng {no}: {why}: '{m.group(0)}'")
        for m in JA_LONG.finditer(s):
            if strip_p(m.group(0)) not in all_src:
                W.append(f"dòng {no}: cụm Nhật dài trong lời giảng không có trong nguồn: '{m.group(0)}'; "
                         "không tự đặt câu Nhật, chỉ dùng câu hoặc cụm có trong khối nguồn")
    for m in UPCOMING.finditer(text):
        E.append(f"dòng {text.count(chr(10), 0, m.start()) + 1}: chuyên đề không nhắc tới chủ đề hay bài sắp tới: '{m.group(0)}'")
    if text.count("!") > 3:
        W.append(f"có {text.count('!')} dấu chấm than")
    words = len(re.findall(r"[A-Za-zÀ-ỹ]+", re.sub(r"[぀-ヿ一-鿿]", "", text)))
    if words > 1700:
        W.append(f"bài dài khoảng {words} chữ; mục tiêu 1.000–1.500, quá 1.700 là phải cắt")

    sp = folder / "sources.json"
    if not sp.exists():
        E.append("chưa có sources.json; chạy trace")
    else:
        src = json.loads(sp.read_text(encoding="utf-8"))
        if src.get("inputs", {}).get("bai_giang_sha256") != sha256(md):
            E.append("bai-giang.md đã đổi sau lần trace; chạy lại trace")
        ex = {norm(e["ja"]): e for e in src.get("examples", [])}
        for p in doc["pairs"]:
            e = ex.get(norm(p["ja"]))
            if e and e.get("vi_differs") and not e.get("vi_note"):
                W.append(f"dòng {p['line']}: bản dịch khác nguồn mà chưa ghi vi_note")
    uniq = len({norm(p["ja"]) for p in doc["pairs"]})
    info = f"{key}: {len(items)} cách nói · {len(doc['pairs'])} cặp H5/H6 ({uniq} câu khác nhau) · khoảng {words} chữ"
    return E, W, info


def cmd_check(key):
    E, W, info = run_check(key)
    print(info)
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
header button{border:1px solid var(--line);background:#fff;border-radius:999px;padding:6px 14px;cursor:pointer;font:inherit;font-size:14px}
header button.on{background:var(--ink);color:#fff;border-color:var(--ink)}
main{max-width:760px;margin:0 auto;padding:24px 18px 80px}article{display:none}article.on{display:block}
.meta{color:var(--muted);font-size:13px}h1{font-size:28px;line-height:1.3;margin:8px 0 16px}
h2{font-size:21px;margin:40px 0 12px;padding-top:12px;border-top:1px solid var(--line)}h3{font-size:17px;margin:28px 0 8px;color:var(--accent)}
h5{font-family:"Hiragino Sans","Yu Gothic","Noto Sans JP",sans-serif;font-size:19px;font-weight:600;margin:18px 0 0;line-height:1.6}
h6{font-size:15px;font-weight:400;color:var(--muted);margin:2px 0 14px}ul{padding-left:22px}li{margin:4px 0}
"""
JS = """const bs=[...document.querySelectorAll('header button')],as=[...document.querySelectorAll('article')];
function show(i){bs.forEach((b,j)=>b.classList.toggle('on',i===j));as.forEach((a,j)=>a.classList.toggle('on',i===j));scrollTo(0,0)}
bs.forEach((b,i)=>b.onclick=()=>show(i));show(0);"""


def cmd_preview(keys):
    try:
        from markdown_it import MarkdownIt
    except ImportError:
        die("Cần gói markdown-it-py: py -m pip install markdown-it-py")
    mdit = MarkdownIt("commonmark")
    bs, arts = [], []
    for key in keys:
        st = load_stage(key)
        md = lecture_dir(key) / "bai-giang.md"
        if not md.exists():
            die(f"Chưa có {rel(md)}")
        bs.append(f"<button>{html.escape(key)}</button>")
        arts.append(f"<article><div class='meta'>{html.escape(key)} · {html.escape(st['level'])}</div>"
                    f"{mdit.render(md.read_text(encoding='utf-8'))}</article>")
    page = ("<!DOCTYPE html><html lang='vi'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>Bài giảng chuyên đề · preview</title><style>{CSS}</style></head><body><header><strong>Bài giảng chuyên đề</strong>"
            f"{''.join(bs)}</header><main>{''.join(arts)}</main><script>{JS}</script></body></html>")
    out = OUT / "PREVIEW.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"Đã dựng {rel(out)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("brief", "trace", "check"):
        sub.add_parser(n).add_argument("key")
    sub.add_parser("preview").add_argument("keys", nargs="+")
    a = ap.parse_args()
    if a.cmd == "brief":
        cmd_brief(a.key)
    elif a.cmd == "trace":
        cmd_trace(a.key)
    elif a.cmd == "check":
        sys.exit(cmd_check(a.key))
    else:
        cmd_preview(a.keys)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.exit(0)
