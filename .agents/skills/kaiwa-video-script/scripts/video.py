#!/usr/bin/env python3
"""Công cụ cho skill kaiwa-video-script: dựng kịch bản video NotebookLM từ bài giảng text đã duyệt.

Từ gốc repo:
  py -X utf8 .agents/skills/kaiwa-video-script/scripts/video.py build T-002
  py -X utf8 .agents/skills/kaiwa-video-script/scripts/video.py check T-002
  py -X utf8 .agents/skills/kaiwa-video-script/scripts/video.py queue --next 6
  py -X utf8 .agents/skills/kaiwa-video-script/scripts/video.py status
  py -X utf8 .agents/skills/kaiwa-video-script/scripts/video.py site     # dựng lại dữ liệu trang HuongDan.html

build: đọc bài giảng (chủ đề hoặc chuyên đề), dựng khung KichBan_<mã>.md với mọi câu Nhật/Việt điền sẵn
       và các chỗ {{…}} để người viết điền. Không ghi đè kịch bản đã có, trừ khi --force.
check: kiểm kịch bản đối chiếu bài giảng; khi không còn lỗi thì sinh TuyChinh_<mã>.txt.
check và mark tự cập nhật dữ liệu trang HuongDan.html (kaiwa_skill/planning/video_script/).
Script chỉ kiểm định dạng và truy vết, không nghiệm thu chất lượng giảng.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PLAN = ROOT / "kaiwa_skill" / "planning"
V10 = PLAN / "v10" / "KAIWA_CHANG_V10.jsonl"
TOPIC_DIRS = [PLAN / "topic_lecture" / "topics", PLAN / "topic_lecture" / "pilot"]
SJ_DIR = PLAN / "specialty_lecture" / "pilot"
OUT = Path(os.environ.get("KAIWA_VIDEO_DIR") or PLAN / "video_script" / "bai")
GUIDE = PLAN / "video_script" / "guide_kaiwa.md"
SKILL = "kaiwa-video-script"

JA = re.compile(r"[぀-ヿ一-鿿]")
LABEL = re.compile(r"^([^:：]{1,24})[:：]\s+(.*)$")
LINE = re.compile(r"^\*\*([^*]+?):\*\*\s?(.*)$")
ALLOWED = {"Lời kể", "Tiêu đề", "Trên màn hình", "Lời giảng", "Mẫu", "Nghĩa", "Cấu trúc", "Hội thoại",
           "A", "A dịch", "B", "B dịch", "Nhật", "Việt", "Tô màu", "Tô màu Việt", "Giảng", "Tình huống",
           "Câu nên nói trôi"}
FORBIDDEN = [(re.compile(r"chặng", re.I), "từ 'chặng'"),
             (re.compile(r"\bsj-(so|trung|thuong)-\d+|\b[STH]-\d{3}\b"), "mã chặng"),
             (re.compile(r"(?<!dây )(?<!ổ )nguồn|kịch bản|tài liệu|\bguide\b|NotebookLM", re.I), "nhắc tới nguồn, kịch bản, công cụ"),
             (re.compile(r"[《》｜【】]"), "ký hiệu cấm"),
             (re.compile(r"<!--"), "chú thích HTML")]


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(2)


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rel(p):
    p = Path(p).resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return p.as_posix()


def norm(s):
    return re.sub(r"\s+", "", s or "").replace("*", "")


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def stages():
    rows = []
    for line in V10.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            code = r.get("display_code") if r.get("stage_kind") == "topic" else r.get("key")
            rows.append({"code": code, "kind": r.get("stage_kind"), "level": r.get("level"), "title": r.get("title_vi") or r.get("title")})
    return rows


def stage_row(code):
    for r in stages():
        if r["code"] == code:
            return r
    die(f"Không thấy {code} trong V10")


def lecture_of(code):
    """Trả (đường dẫn bài giảng, loại, đã duyệt?)."""
    if code.startswith("sj-"):
        d = SJ_DIR / code
        src = d / "sources.json"
        ok = src.exists() and json.loads(src.read_text(encoding="utf-8")).get("status") == "reviewed"
        return d / "bai-giang.md", "chuyen_de", ok
    for base in TOPIC_DIRS:
        d = base / code
        if (d / "bai-giang.md").exists():
            st = d / "status.json"
            ok = st.exists() and json.loads(st.read_text(encoding="utf-8")).get("state") == "approved"
            return d / "bai-giang.md", "chu_de", ok
    return TOPIC_DIRS[0] / code / "bai-giang.md", "chu_de", False


# ---------- đọc bài giảng ----------

def parse_lecture(text):
    """Tách bài giảng thành H1, mở đầu, các H2; mỗi H2 có H3, dòng văn, nhóm cặp câu."""
    doc = {"h1": "", "opening": [], "h2": []}
    h2 = h3 = None
    pending = None
    group, last_kind = 0, None
    lead = ""
    for raw in text.splitlines():
        line = raw.rstrip()
        s = line.strip()
        if line.startswith("# "):
            doc["h1"] = line[2:].strip()
            continue
        if line.startswith("## "):
            h2 = {"title": line[3:].strip(), "h3": [], "prose": [], "pairs": []}
            h3 = None
            lead = ""
            doc["h2"].append(h2)
            group += 1
            continue
        if line.startswith("### "):
            h3 = {"title": line[4:].strip(), "prose": [], "pairs": []}
            lead = ""
            if h2:
                h2["h3"].append(h3)
            group += 1
            continue
        if line.startswith("##### "):
            pending = line[6:].strip()
            continue
        if line.startswith("###### "):
            vi = line[7:].strip()
            vi = vi[2:].strip() if vi.startswith("→ ") else vi
            m = LABEL.match(vi)
            spk, vtext = (m.group(1), m.group(2)) if m and not JA.search(m.group(1)) and len(m.group(1)) <= 16 else ("", vi)
            pair = {"ja": pending or "", "vi": vtext, "vi_full": vi, "speaker": spk, "group": group, "lead": lead}
            target = h3 if h3 is not None else h2
            if target is not None:
                target["pairs"].append(pair)
            if h2 is not None and target is not h2:
                h2["pairs"].append(pair)
            pending = None
            continue
        if not s:
            continue
        group += 1
        lead = s.rstrip(":") if s.endswith(":") else ""
        if h2 is None:
            doc["opening"].append(s)
        else:
            (h3 if h3 is not None else h2)["prose"].append(s)
    return doc


def field(prose, name):
    for p in prose:
        if p.startswith(f"**{name}:**"):
            return p[len(name) + 5:].strip()
    return ""


def bullets(prose):
    return [p[2:].strip() for p in prose if p.startswith("- ")]


def pair_map(doc):
    m = {}
    for h2 in doc["h2"]:
        for p in h2["pairs"]:
            m.setdefault(norm(p["ja"]), set()).update({norm(p["vi"]).rstrip("."), norm(p.get("vi_full", p["vi"])).rstrip(".")})
    return m


# ---------- dựng khung ----------

PH = "{{%s}}"
LATIN = re.compile(r"[A-Za-zÀ-ỹ]")


def mau_line(raw):
    m = raw.strip().replace(" và ", " ／ ").replace("（", "(").replace("）", ")")
    if LATIN.search(m):
        return PH % f"chỉ phần tiếng Nhật, nhiều mẫu nối bằng ／: {m}"
    return m


def short_or_ph(text, limit, hint):
    text = text.strip().strip('"')
    if not text:
        return PH % hint
    text = text.replace("（", "(").replace("）", ")")
    if len(text.split()) > limit:
        return PH % f"{hint}, rút từ: {text}"
    return text


def emit_single(out, p, situation=None):
    if situation is not None:
        out.append(f"**Tình huống:** {PH % situation}")
    out += [f"**Nhật:** {p['ja']}", f"**Việt:** {p['vi']}",
            f"**Tô màu:** {PH % 'đoạn cần tô trong câu Nhật, chép đúng y – không cần thì xóa dòng này và dòng Tô màu Việt'}",
            f"**Tô màu Việt:** {PH % 'cụm tương ứng trong câu Việt, chép đúng y'}",
            f"**Giảng:** {PH % 'TÙY CHỌN 1–3 câu về cách ghép hay sắc thái, không lặp lại câu – không cần thì xóa dòng'}", ""]


def emit_dialogue(out, ps, name):
    out.append(f"**Hội thoại:** {name or PH % 'tên cảnh ngắn'}")
    roles = {}
    for p in ps:
        key = p["speaker"] or f"_{len(roles)}"
        if p["speaker"] and key not in roles:
            roles[key] = "AB"[len(roles) % 2]
        r = roles.get(key) or "AB"[ps.index(p) % 2]
        out += [f"**{r}:** {p['ja']}", f"**{r} dịch:** {p['vi']}"]
    out += [f"**Tô màu:** {PH % 'đoạn cần tô, nhiều đoạn cách nhau bằng dấu chấm phẩy – không cần thì xóa dòng này và dòng Tô màu Việt'}",
            f"**Tô màu Việt:** {PH % 'cụm tương ứng trong câu Việt, cùng số đoạn'}",
            f"**Giảng:** {PH % 'TÙY CHỌN 1–2 câu sau khi đọc hết đoạn – không cần thì xóa dòng'}", ""]


def groups_of(pairs):
    gs = []
    for p in pairs:
        if gs and gs[-1][0]["group"] == p["group"]:
            gs[-1].append(p)
        else:
            gs.append([p])
    return gs


def build_topic(doc, row):
    secs = {h["title"]: h for h in doc["h2"]}
    o = [f"# {doc['h1']}", "", "## 1. Mở màn", "",
         f"**Lời kể:** {PH % '50–100 chữ, viết lại từ đoạn mở đầu của bài giảng, giọng mình, kết bằng câu hỏi dẫn vào chủ đề'}", "",
         "## 2. Tổng quan chủ đề", "", f"**Tiêu đề:** {doc['h1']}", "", "**Trên màn hình:**"]
    tq = secs.get("Tổng quan chủ đề", {"prose": []})
    items = [b.split(":")[0] for b in bullets(tq["prose"])] or [PH % "3–6 ý ngắn"]
    o += [f"- {i}" for i in items] + ["",
          f"**Lời giảng:** {PH % '80–150 chữ tóm phần Tổng quan chủ đề của bài giảng: đi qua những phần nào, nói với ai ở mức lịch sự nào, phần nào thuộc chủ đề khác'}",
          "", "## 3. Mẫu câu cần nắm", "",
          f"**Lời giảng:** {PH % '1–2 câu dẫn, theo câu dẫn của mục ngữ pháp trong bài giảng'}", ""]
    gram = secs.get("Mẫu ngữ pháp cần nắm", {"h3": []})
    for i, h in enumerate(gram["h3"], 1):
        mau, _, nghia = h["title"].partition(":")
        o += [f"### 3.{i} {h['title'].replace('（', '(').replace('）', ')')}", "", f"**Mẫu:** {mau_line(mau)}",
              f"**Nghĩa:** {short_or_ph(nghia, 8, 'nghĩa ≤ 8 từ')}", "**Trên màn hình:**",
              f"- {PH % '2–4 ý ngắn ≤ 12 từ, lấy từ Ý nghĩa và Dùng khi nào'}"]
        cau = field(h["prose"], "Cấu trúc")
        o += [f"**Cấu trúc:** {short_or_ph(cau, 14, 'một dòng công thức, phần giải thích đưa vào Lời giảng') if cau else PH % 'công thức một dòng – không có thì xóa dòng'}", "",
              f"**Lời giảng:** {PH % '2–5 câu viết lại Ý nghĩa và Dùng khi nào của bài giảng; không thêm dữ kiện'}", ""]
        for g in groups_of(h["pairs"]):
            for p in g:
                emit_single(o, p)
    n = 4
    if "Lưu ý thực tế" in secs:
        notes = [re.match(r"\*\*(.+?)\.?\*\*", p).group(1) for p in secs["Lưu ý thực tế"]["prose"] if re.match(r"\*\*(.+?)\*\*", p)]
        o += [f"## {n}. Lưu ý thực tế", "", "**Trên màn hình:**"] + [f"- {x}" for x in notes] + ["",
              f"**Lời giảng:** {PH % 'gom mọi lưu ý của bài giảng, giữ nguyên mức thường, có thể, tùy nơi; không thêm dữ kiện'}", ""]
        n += 1
    sit = secs.get("Các tình huống có thể gặp", {"h3": [], "prose": []})
    total = 0
    o += [f"## {n}. Các tình huống có thể gặp", "",
          f"**Lời giảng:** {PH % 'nói có bao nhiêu tình huống, chia mấy nhóm, theo trình tự nào'}", ""]
    for j, h in enumerate(sit["h3"], 1):
        names = []
        for p in h["prose"]:
            m = re.match(r"\*\*(\d+)\.\s*(.+?)\.?\*\*", p)
            if m:
                names.append((m.group(1), m.group(2)))
        total += len(names)
        o += [f"### {n}.{j} {h['title']}", "", "**Trên màn hình:**"] + [f"- {nm}" for _, nm in names] + ["",
              f"**Lời kể:** {PH % '2–4 câu kể gọn cả nhóm, giữ đúng ai nói gì, thì, điều kiện, mức chắc chắn'}", ""]
        o.append(PH % "GIỮ 2 câu then chốt (tối đa 3) của nhóm, ưu tiên câu chưa dùng ở mục Mẫu câu; XÓA các khối còn lại và xóa dòng này")
        o.append("")
        for g in groups_of(h["pairs"]):
            for p in g:
                emit_single(o, p, situation="1 câu tả cảnh, theo đúng mô tả tình huống trong bài giảng")
        o[-1:] = [""]
    tk = secs.get("Tổng kết", {"prose": [], "pairs": []})
    o += [f"## {n + 1}. Tổng kết", "", "**Trên màn hình:**",
          f"- {PH % '4–6 ý ≤ 10 từ, rút từ danh sách ý cốt lõi của Tổng kết bài giảng'}", "",
          f"**Lời giảng:** {PH % '3–5 câu, theo đoạn và danh sách Tổng kết của bài giảng'}", "", "**Câu nên nói trôi:**", ""]
    for p in tk["pairs"]:
        o += [f"**Nhật:** {p['ja']}", f"**Việt:** {p['vi']}", ""]
    return "\n".join(o), {"grammar": len(gram["h3"]), "notes": "Lưu ý thực tế" in secs,
                          "situations": total, "situation_groups": len(sit["h3"])}


def build_sj(doc, row):
    o = [f"# {doc['h1']}", "", "## 1. Mở màn", "",
         f"**Lời kể:** {PH % '50–100 chữ, viết lại từ đoạn mở đầu của bài giảng, giọng mình, kết bằng câu hỏi dẫn vào bài'}", "",
         "## 2. Tổng quan", "", f"**Tiêu đề:** {doc['h1']}", "", "**Trên màn hình:**"]
    secs = doc["h2"]
    tq = next((h for h in secs if h["title"] == "Tổng quan"), {"prose": []})
    o += [f"- {short_or_ph(b.rstrip('.'), 12, 'cụm Nhật: việc nó làm, ≤ 12 từ')}" for b in bullets(tq["prose"])] + ["",
          f"**Lời giảng:** {PH % '60–120 chữ theo phần Tổng quan của bài giảng'}", ""]
    items = [h for h in secs if h["title"] not in ("Tổng quan", "Phân biệt các cách nói dễ nhầm", "Tổng kết")]
    for i, h in enumerate(items, 1):
        mau, _, nghia = h["title"].partition(":")
        o += [f"## 3.{i} {h['title'].replace('（', '(').replace('）', ')')}", "", f"**Mẫu:** {mau_line(mau)}", f"**Nghĩa:** {PH % 'nghĩa ≤ 8 từ; mục có hai chữ thì một nghĩa chung'}",
              "**Trên màn hình:**", f"- {PH % '3–4 ý ngắn ≤ 12 từ, từ Dùng khi nào và Sắc thái'}"]
        cau = field(h["prose"], "Cấu trúc")
        if cau:
            o.append(f"**Cấu trúc:** {short_or_ph(cau, 14, 'một dòng công thức, phần giải thích đưa vào Lời giảng')}")
        o += ["", f"**Lời giảng:** {PH % '3–6 câu viết lại Ý nghĩa, Dùng khi nào, Sắc thái của bài giảng; không thêm dữ kiện'}", ""]
        for g in groups_of(h["pairs"]):
            if len(g) > 1:
                emit_dialogue(o, g, g[0]["lead"])
            else:
                emit_single(o, g[0])
    n = 4
    pb = next((h for h in secs if h["title"] == "Phân biệt các cách nói dễ nhầm"), None)
    if pb:
        o += [f"## {n}. Phân biệt các cách nói dễ nhầm", "", "**Trên màn hình:**",
              f"- {PH % '3–5 dòng dạng: tình huống bị kẹt → cách nói nên dùng'}", "",
              f"**Lời giảng:** {PH % 'theo phần Phân biệt của bài giảng'}", ""]
        n += 1
    tk = next((h for h in secs if h["title"] == "Tổng kết"), {"pairs": []})
    o += [f"## {n}. Tổng kết", "", "**Trên màn hình:**", f"- {PH % '3–5 ý ≤ 10 từ từ danh sách Tổng kết của bài giảng'}", "",
          f"**Lời giảng:** {PH % '2–4 câu theo đoạn Tổng kết của bài giảng'}", "", "**Câu nên nói trôi:**", ""]
    for p in tk["pairs"]:
        o += [f"**Nhật:** {p['ja']}", f"**Việt:** {p['vi']}", ""]
    return "\n".join(o), {"items": len(items), "compare": bool(pb),
                          "dialogues": sum(1 for h in items for g in groups_of(h["pairs"]) if len(g) > 1)}


def out_dir(code):
    return OUT / code


def cmd_build(code, force=False, allow_unapproved=False):
    row = stage_row(code)
    lec, kind, ok = lecture_of(code)
    if not lec.exists():
        die(f"Chưa có bài giảng {rel(lec)}")
    if not ok and not allow_unapproved:
        die(f"Bài giảng {code} chưa duyệt (chủ đề: approved; chuyên đề: reviewed). Thêm --allow-unapproved nếu chủ dự án cho phép.")
    d = out_dir(code)
    ks = d / f"KichBan_{code}.md"
    if ks.exists() and not force:
        die(f"Đã có {rel(ks)}; sửa trực tiếp, hoặc --force để dựng lại từ đầu")
    doc = parse_lecture(lec.read_text(encoding="utf-8"))
    text, counts = (build_sj if kind == "chuyen_de" else build_topic)(doc, row)
    d.mkdir(parents=True, exist_ok=True)
    ks.write_text(text.rstrip() + "\n", encoding="utf-8")
    meta = {"code": code, "kind": kind, "level": row["level"], "title": doc["h1"], "skill": SKILL,
            "status": "draft", "lecture": rel(lec), "lecture_sha256": sha256(lec),
            "built_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "counts": counts}
    write_json(d / "_phu" / "meta.json", meta)
    print(f"Đã dựng {rel(ks)} ({kind}, {counts}). Điền mọi chỗ {{{{…}}}} rồi chạy check.")


# ---------- kiểm ----------

def parse_script(text):
    s = {"h1": [], "h2": [], "h3": [], "blocks": [], "screen": {}, "errors": [], "warnings": [], "lines": text.splitlines()}
    h2 = h3 = None
    cur = None
    key = None
    for no, raw in enumerate(s["lines"], 1):
        line = raw.rstrip()
        if line.startswith("# "):
            s["h1"].append(line[2:].strip())
            continue
        if line.startswith("## "):
            h2, h3, cur, key = line[3:].strip(), None, None, None
            s["h2"].append(h2)
            continue
        if line.startswith("### "):
            h3, cur, key = line[4:].strip(), None, None
            s["h3"].append((h2, h3))
            continue
        if line.startswith("#"):
            s["errors"].append(f"dòng {no}: chỉ dùng tiêu đề #, ##, ###")
        if line.startswith(">"):
            s["errors"].append(f"dòng {no}: không dùng blockquote")
        if not line.strip():
            if cur is not None and cur.get("kind"):
                cur = None
            key = None
            continue
        if line.startswith("- "):
            if key == "Trên màn hình":
                s["screen"].setdefault((h2, h3), []).append((no, line[2:].strip()))
            else:
                s["warnings"].append(f"dòng {no}: gạch đầu dòng chỉ dùng sau **Trên màn hình:**")
            continue
        m = LINE.match(line)
        if not m:
            s["errors"].append(f"dòng {no}: dòng không có nhãn hợp lệ: {line[:60]}")
            continue
        lab, val = m.group(1).strip(), m.group(2).strip()
        if lab not in ALLOWED:
            s["errors"].append(f"dòng {no}: nhãn không dùng được: **{lab}:**")
            continue
        key = lab
        if lab in ("Hội thoại", "Tình huống") or (lab in ("Nhật", "A", "B") and (cur is None or not cur.get("kind"))):
            cur = {"kind": "dialogue" if lab == "Hội thoại" else "single", "h2": h2, "h3": h3, "line": no,
                   "turns": [], "hl": None, "hlvi": None, "name": val if lab == "Hội thoại" else ""}
            s["blocks"].append(cur)
            if lab in ("Hội thoại", "Tình huống"):
                continue
        if lab in ("Nhật", "A", "B"):
            cur["turns"].append({"role": lab, "ja": val, "vi": None, "line": no})
        elif lab in ("Việt", "A dịch", "B dịch"):
            if cur is None or not cur["turns"] or cur["turns"][-1]["vi"] is not None:
                s["errors"].append(f"dòng {no}: **{lab}:** không đứng sau câu Nhật tương ứng")
            else:
                want = "Việt" if cur["turns"][-1]["role"] == "Nhật" else cur["turns"][-1]["role"] + " dịch"
                if lab != want:
                    s["errors"].append(f"dòng {no}: sau **{cur['turns'][-1]['role']}:** phải là **{want}:**")
                cur["turns"][-1]["vi"] = val
                cur["turns"][-1]["vline"] = no
        elif lab == "Tô màu" and cur is not None:
            cur["hl"] = (no, val)
        elif lab == "Tô màu Việt" and cur is not None:
            cur["hlvi"] = (no, val)
    return s


def expected_h2(kind, has_notes, has_compare):
    if kind == "chu_de":
        seq = ["Mở màn", "Tổng quan chủ đề", "Mẫu câu cần nắm"] + (["Lưu ý thực tế"] if has_notes else []) + \
              ["Các tình huống có thể gặp", "Tổng kết"]
        return [f"{i}. {t}" for i, t in enumerate(seq, 1)]
    return None


def run_check(code):
    d = out_dir(code)
    ks = d / f"KichBan_{code}.md"
    mp = d / "_phu" / "meta.json"
    if not ks.exists() or not mp.exists():
        return [f"chưa có {rel(ks)} hoặc meta; chạy build"], [], None, None
    meta = json.loads(mp.read_text(encoding="utf-8"))
    lec = ROOT / meta["lecture"]
    ldoc = parse_lecture(lec.read_text(encoding="utf-8"))
    pmap = pair_map(ldoc)
    text = ks.read_text(encoding="utf-8")
    s = parse_script(text)
    E, W = s["errors"], s["warnings"]
    kind = meta["kind"]
    if sha256(lec) != meta["lecture_sha256"]:
        W.append("bài giảng đã đổi sau lần build; đối chiếu lại câu và nội dung")
    if "{{" in text:
        E.append(f"còn {text.count('{{')} chỗ {{{{…}}}} chưa điền")
    if s["h1"] != [ldoc["h1"]]:
        E.append(f"H1 phải đúng tên bài giảng: '{ldoc['h1']}'")

    lsecs = {h["title"]: h for h in ldoc["h2"]}
    if kind == "chu_de":
        exp = expected_h2(kind, "Lưu ý thực tế" in lsecs, False)
        if s["h2"] != exp:
            E.append("các mục H2 phải là: " + " | ".join(exp))
        grams = [h["title"] for h in lsecs.get("Mẫu ngữ pháp cần nắm", {"h3": []})["h3"]]
        got = [t for (a, t) in s["h3"] if a == "3. Mẫu câu cần nắm"]
        if len(got) != len(grams):
            E.append(f"mục Mẫu câu có {len(got)} mẫu, bài giảng có {len(grams)}")
        nsit = sum(1 for h in lsecs.get("Các tình huống có thể gặp", {"h3": []})["h3"]
                   for p in h["prose"] if re.match(r"\*\*\d+\.", p))
        sit_h2 = next((h for h in s["h2"] if h.endswith("Các tình huống có thể gặp")), None)
        listed = sum(len(v) for (a, b), v in s["screen"].items() if a == sit_h2 and b)
        if listed != nsit:
            E.append(f"danh sách Trên màn hình của các nhóm tình huống có {listed} tình huống, bài giảng có {nsit}")
        for (a, b) in s["h3"]:
            if a == sit_h2:
                k = sum(1 for bl in s["blocks"] if bl["h2"] == a and bl["h3"] == b)
                if k == 0:
                    E.append(f"nhóm '{b}' chưa có câu then chốt")
                elif k > 3:
                    W.append(f"nhóm '{b}' có {k} câu; nên 2, tối đa 3")
    else:
        items = [h["title"] for h in ldoc["h2"] if h["title"] not in ("Tổng quan", "Phân biệt các cách nói dễ nhầm", "Tổng kết")]
        exp = ["1. Mở màn", "2. Tổng quan"] + [f"3.{i} {t}" for i, t in enumerate(items, 1)]
        nxt = 4
        if "Phân biệt các cách nói dễ nhầm" in lsecs:
            exp.append(f"{nxt}. Phân biệt các cách nói dễ nhầm")
            nxt += 1
        exp.append(f"{nxt}. Tổng kết")
        key2 = lambda h: re.sub(r"[（）()]", "", h.split(":")[0])
        if [key2(h) for h in s["h2"]] != [key2(h) for h in exp]:
            E.append("các mục H2 phải theo bài giảng: " + " | ".join(h.split(":")[0] for h in exp))

    for need in ("Lời kể", "Lời giảng"):
        if f"**{need}:**" not in text:
            E.append(f"thiếu **{need}:**")
    if "**Câu nên nói trôi:**" not in text:
        E.append("thiếu **Câu nên nói trôi:** ở Tổng kết")

    seen = []
    for bl in s["blocks"]:
        if not bl["turns"]:
            E.append(f"dòng {bl['line']}: khối chưa có câu Nhật")
            continue
        ja_all = " ".join(t["ja"] for t in bl["turns"])
        vi_all = " ".join(t["vi"] or "" for t in bl["turns"])
        for t in bl["turns"]:
            if t["vi"] is None:
                E.append(f"dòng {t['line']}: câu Nhật chưa có bản dịch ngay sau")
            k = norm(t["ja"])
            if k not in pmap:
                E.append(f"dòng {t['line']}: câu Nhật không có trong bài giảng: {t['ja']}")
            elif t["vi"] is not None and norm(t["vi"]).rstrip(".") not in pmap[k]:
                E.append(f"dòng {t['line']}: bản dịch khác bài giảng: {t['vi']}")
        if bl["kind"] == "dialogue":
            roles = [t["role"] for t in bl["turns"]]
            if any(r not in ("A", "B") for r in roles):
                E.append(f"dòng {bl['line']}: hội thoại chỉ dùng **A:** và **B:**")
            if len(roles) < 2:
                W.append(f"dòng {bl['line']}: hội thoại chỉ có một lượt; dùng **Nhật:** thay vì **Hội thoại:**")
        elif any(t["role"] != "Nhật" for t in bl["turns"]):
            E.append(f"dòng {bl['line']}: câu đơn dùng **Nhật:**/**Việt:**; hội thoại phải mở bằng **Hội thoại:**")
        hl, hv = bl["hl"], bl["hlvi"]
        if bool(hl) != bool(hv):
            E.append(f"dòng {bl['line']}: **Tô màu:** và **Tô màu Việt:** phải đi cùng nhau")
        if hl and hv:
            a = [x.strip() for x in hl[1].split(";") if x.strip()]
            b = [x.strip() for x in hv[1].split(";") if x.strip()]
            if len(a) != len(b):
                E.append(f"dòng {hl[0]}: số đoạn Tô màu ({len(a)}) khác Tô màu Việt ({len(b)})")
            for x in a:
                if x not in ja_all:
                    E.append(f"dòng {hl[0]}: đoạn tô '{x}' không nằm nguyên văn trong câu Nhật của khối")
            for x in b:
                if x not in vi_all:
                    E.append(f"dòng {hv[0]}: đoạn tô '{x}' không nằm nguyên văn trong câu Việt của khối")
        in_tk = bl["h2"] and bl["h2"].endswith("Tổng kết")
        for t in bl["turns"]:
            if in_tk and not any(norm(t["ja"]) in x for x in seen):
                W.append(f"dòng {t['line']}: câu nên nói trôi chưa xuất hiện ở phần trên")
            if not in_tk:
                seen.append(norm(t["ja"]))

    for i, l in enumerate(s["lines"], 1):
        if (l.startswith(("#", "**Mẫu:**", "**Cấu trúc:**", "**Nghĩa:**", "- ", "**Tiêu đề:**"))) and re.search(r"[（）]", l):
            E.append(f"dòng {i}: chữ hiện trên màn hình không dùng ngoặc toàn góc （ ）; dùng ( ) thường: {l[:60]}")
        if l.startswith("**Mẫu:**") and LATIN.search(l[8:]):
            W.append(f"dòng {i}: dòng Mẫu chỉ nên có tiếng Nhật; nhiều mẫu nối bằng ／")
        if l.startswith("**Cấu trúc:**") and len(l.split()) > 22:
            W.append(f"dòng {i}: Cấu trúc dài; thẻ công thức chỉ nên là một dòng ngắn, phần giải thích đưa vào Lời giảng")
    for (a, b), items in s["screen"].items():
        for no, it in items:
            if len(it.split()) > 16:
                W.append(f"dòng {no}: ý trên màn hình dài {len(it.split())} chữ; nên ≤ 12")
    verbatim = set()
    for bl in s["blocks"]:
        for t in bl["turns"]:
            verbatim.update({t["line"], t.get("vline", -1)})
        for h in (bl["hl"], bl["hlvi"]):
            if h:
                verbatim.add(h[0])
    for i, l in enumerate(s["lines"], 1):
        if l.startswith("# ") or l.startswith("**Tiêu đề:**"):
            verbatim.add(i)
    for rx, why in FORBIDDEN:
        for m in rx.finditer(text):
            if text.count(chr(10), 0, m.start()) + 1 in verbatim:
                continue
            E.append(f"dòng {text.count(chr(10), 0, m.start()) + 1}: {why}: '{m.group(0)}'")
    words = len(re.findall(r"[A-Za-zÀ-ỹ]+", text))
    limit = 4500 if kind == "chu_de" else 2500
    if words > limit:
        W.append(f"kịch bản khoảng {words} chữ; thường dưới {limit}")
    nja = sum(len(bl["turns"]) for bl in s["blocks"])
    info = {"words": words, "ja": nja, "s": s, "meta": meta}
    return E, W, info, ldoc


# ---------- tùy chỉnh ----------

TC_HEAD = """Bài giảng hội thoại tiếng Nhật, loại {LOAI}: "{TITLE}", trình độ {LEVEL}. {COUNTS}
Chỉ dùng kịch bản KichBan_{CODE} và guide_kaiwa; bỏ qua tài liệu khác. THỜI LƯỢNG KHÔNG GIỚI HẠN. Theo đúng trình tự kịch bản, ĐỦ mọi phần, mọi câu Nhật và mọi lượt hội thoại; không bỏ, gộp hay rút gọn. Ấm áp, thân mật, xưng "mình", gọi "các bạn".
GIỌNG VÀ NHỊP ĐỌC – BẮT BUỘC: theo guide_kaiwa mục 2.1 (tiếng Việt: giọng miền Nam; tiếng Nhật: chậm hơn một chút; hội thoại: đổi giọng nhẹ giữa hai vai).{EXTRA}

TRÌNH TỰ CẢNH BẮT BUỘC (chỉ để dàn dựng – KHÔNG hiện danh sách này lên màn hình), theo guide_kaiwa mục {MUC}:
{SEQ}
{DETAIL}

LỜI ĐỌC – BẮT BUỘC: mọi câu Nhật hiện trên màn hình phải được ĐỌC TO TRỌN VẸN bằng tiếng Nhật, từ chữ đầu đến chữ cuối, rồi đọc câu Việt, rồi mới giảng (guide_kaiwa mục 5).
HỘI THOẠI: mỗi lượt một khung, hai vai hai màu khung và hai nhân vật; KHÔNG hiện chữ "A", "B" (guide_kaiwa mục 3.2).

CHỮ TRÊN MÀN HÌNH – BẮT BUỘC TUYỆT ĐỐI:
1. CHỈ tiếng Việt và tiếng Nhật. CẤM mọi chữ tiếng Anh. Không tự thêm chú thích ngoài kịch bản.{TITLE_NOTE}
2. Khung tiêu đề: CHỈ tên {TEN}, thật to.
3. Câu Nhật và câu Việt XẾP DỌC trong một khung: Nhật trên (chữ lớn, đúng từng chữ), Việt dưới. CẤM đặt cạnh nhau trái – phải. Không cách đọc, furigana, ngoặc; không bao giờ hiện 《 》 ｜ （ ） 【 】.
4. CẤM hiện tên nhãn ("Nhật:", "Việt:", "A:", "B:", "A dịch:", "B dịch:", "Tô màu:", "Lời giảng:", "Lời kể:", "Giảng:", "Tình huống:", "Hội thoại:"…); chỉ hiện nội dung. Không gạch đầu dòng trước câu.
5. Tô nền cùng một màu cho đoạn ở dòng "Tô màu" trong câu Nhật và đoạn ở dòng "Tô màu Việt" trong câu Việt; nhiều đoạn cách nhau bằng dấu chấm phẩy. Không hiện 2 dòng này thành chữ.
6. "Cấu trúc" là thẻ công thức lớn, thành phần tách ô màu. Không bảng.
7. Chỉ xuống dòng sau 、 hoặc 。 hoặc giữa hai cụm nghĩa; cấm ngắt giữa từ hay tên mẫu. Câu dài thì giảm cỡ chữ, không cắt.
8. Chữ trên khung nền trơn, đục, tương phản cao. Hình và nhân vật đặt bên cạnh, KHÔNG BAO GIỜ chồng lên chữ.

Không câu đố, quiz, hỏi đáp. Không nhắc "tài liệu", "nguồn", "kịch bản", "guide", "chặng".
"""


def make_tuychinh(code, info):
    meta, s = info["meta"], info["s"]
    title = s["h1"][0]
    extra_p = out_dir(code) / "_phu" / "TuyChinh_them.txt"
    extra = (" " + extra_p.read_text(encoding="utf-8").strip()) if extra_p.exists() else ""
    if meta["kind"] == "chu_de":
        h3 = lambda prefix: [t.split(" ", 1)[1] for (a, t) in s["h3"] if a.startswith(prefix)]
        gram = [t.split(":")[0] for t in h3("3. ")]
        sit_h2 = next(h for h in s["h2"] if h.endswith("Các tình huống có thể gặp"))
        groups = [t.split(" ", 1)[1] for (a, t) in s["h3"] if a == sit_h2]
        c = meta["counts"]
        counts = f"Có {len(gram)} mẫu câu" + (f", {len(s['screen'].get(('4. Lưu ý thực tế', None), []))} lưu ý thực tế" if c.get("notes") else "") + \
                 f", {c.get('situations')} tình huống chia {len(groups)} nhóm."
        nsit = sit_h2.split(".")[0]
        seq = [f'Khung tiêu đề "{title}"', "1 Mở màn", f"2 Tổng quan chủ đề ({len(s['screen'].get(('2. Tổng quan chủ đề', None), []))} ý)",
               "3 Mẫu câu: " + " → ".join(f"3.{i} {g}" for i, g in enumerate(gram, 1))]
        if c.get("notes"):
            seq.append("4 Lưu ý thực tế")
        seq.append(f"{nsit} Tình huống: " + " → ".join(f"{nsit}.{i} {g}" for i, g in enumerate(groups, 1)))
        seq.append(f"{int(nsit) + 1} Tổng kết và câu nên nói trôi")
        detail = ("Mỗi mẫu câu mở bằng tên mẫu thật to và nghĩa ngay dưới. Mỗi nhóm tình huống: danh sách tình huống trên màn hình, "
                  "kể ngắn, rồi từng câu then chốt với hình minh họa đúng cảnh.")
        loai, muc, ten = "CHỦ ĐỀ", "4.1", "chủ đề"
    else:
        items = [h.split(" ", 1)[1].split(":")[0] for h in s["h2"] if re.match(r"3\.\d+ ", h)]
        nd = sum(1 for b in s["blocks"] if b["kind"] == "dialogue")
        counts = f"Có {len(items)} cách nói và {nd} đoạn hội thoại."
        seq = [f'Khung tiêu đề "{title}"', "1 Mở màn", f"2 Tổng quan ({len(items)} thẻ cách nói)"] + \
              [f"3.{i} {t}" for i, t in enumerate(items, 1)]
        rest = [h for h in s["h2"] if re.match(r"[45]\. ", h)]
        for h in rest:
            seq.append(h.replace(". ", " ", 1) + (" (sơ đồ chọn đường)" if "Phân biệt" in h else " và câu nên nói trôi"))
        detail = ("Mỗi cách nói mở chương bằng cụm Nhật thật to và nghĩa ngay dưới, các ý trên màn hình, thẻ cấu trúc nếu có, "
                  "rồi từng đoạn hội thoại với hình minh họa đúng cảnh.")
        loai, muc, ten = "CHUYÊN ĐỀ", "4.2", "chuyên đề"
    return TC_HEAD.format(LOAI=loai, TITLE=title, LEVEL=meta["level"], COUNTS=counts, CODE=code, EXTRA=extra,
                          MUC=muc, SEQ=" → ".join(seq), DETAIL=detail, TEN=ten,
                          TITLE_NOTE=(f' Ngoại lệ duy nhất: khung tiêu đề giữ nguyên chữ của tên "{title}" như đã viết.' if re.search(r"[A-Za-z]", title) else ""))


def cmd_check(code):
    E, W, info, _ = run_check(code)
    if info:
        print(f"{code}: {info['ja']} câu Nhật · khoảng {info['words']} chữ")
    for e in E:
        print(f"LỖI  {e}")
    for w in W:
        print(f"CẢNH BÁO  {w}")
    if E:
        print(f"CHƯA ĐẠT: {len(E)} lỗi · {len(W)} cảnh báo")
        return 1
    d = out_dir(code)
    tc = make_tuychinh(code, info)
    (d / f"TuyChinh_{code}.txt").write_text(tc, encoding="utf-8")
    meta = info["meta"]
    if meta.get("status") == "draft":
        meta["status"] = "checked"
    meta["checked_at"] = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    meta["kichban_sha256"] = sha256(d / f"KichBan_{code}.md")
    meta["check"] = {"ja": info["ja"], "words": info["words"], "warnings": len(W)}
    write_json(d / "_phu" / "meta.json", meta)
    print(f"ĐẠT · {len(W)} cảnh báo · đã sinh {rel(d / f'TuyChinh_{code}.txt')} ({len(tc)} ký tự)")
    refresh_site(code)
    if len(tc) > 4500:
        print("CẢNH BÁO  tùy chỉnh dài; nếu NotebookLM báo quá dài, bỏ khối CHỮ TRÊN MÀN HÌNH (đã có trong guide)")
    return 0


def refresh_site(code=None):
    """Cập nhật dữ liệu trang HuongDan.html (không làm hỏng lệnh gọi nếu lỗi). Bỏ qua khi chạy ở thư mục xuất riêng."""
    if os.environ.get("KAIWA_VIDEO_DIR"):
        return
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import build_site
        if code:
            build_site.refresh(code)
        else:
            n = build_site.build_all()
            print(f"Đã dựng dữ liệu HuongDan.html – {n} chặng. Bấm F5 trang để xem.")
    except Exception as e:
        print(f"CẢNH BÁO  chưa cập nhật được HuongDan.html: {e}")


def cmd_mark(code, state, note):
    mp = out_dir(code) / "_phu" / "meta.json"
    if not mp.exists():
        die("chưa build")
    meta = json.loads(mp.read_text(encoding="utf-8"))
    if state == "reviewed":
        E, _, _, _ = run_check(code)
        if E:
            die("check còn lỗi")
    meta["status"] = state
    meta.setdefault("history", []).append({"at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                                           "state": state, "note": note or ""})
    write_json(mp, meta)
    print(f"{code}: {state}")
    refresh_site(code)


def cmd_queue(n, level=None, kind=None):
    out = []
    for r in stages():
        if level and r["level"] != level:
            continue
        k = "chuyen_de" if r["kind"] == "speak_japanese" else "chu_de"
        if kind and k != kind:
            continue
        lec, _, ok = lecture_of(r["code"])
        mp = out_dir(r["code"]) / "_phu" / "meta.json"
        if mp.exists():
            st = json.loads(mp.read_text(encoding="utf-8")).get("status")
            if st in ("draft", "needs_fix"):
                out.insert(0, {**r, "title": f"{r['title']} [đang dở: {st}]"})
        elif ok:
            out.append(r)
    for r in out[:n]:
        print(f"{r['code']}\t{r['level']}\t{r['title']}")
    print(f"({len(out)} chặng cần làm: kịch bản dở hoặc cần sửa trước, rồi chặng có bài giảng đã duyệt chưa có kịch bản)")


def cmd_status():
    tot = {}
    for r in stages():
        lec, k, ok = lecture_of(r["code"])
        mp = out_dir(r["code"]) / "_phu" / "meta.json"
        st = json.loads(mp.read_text(encoding="utf-8"))["status"] if mp.exists() else ("chờ" if ok else "chưa có bài giảng duyệt")
        key = (k, st)
        tot[key] = tot.get(key, 0) + 1
    for (k, st), n in sorted(tot.items()):
        print(f"{k:10} {st:28} {n}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("code")
    b.add_argument("--force", action="store_true")
    b.add_argument("--allow-unapproved", action="store_true")
    sub.add_parser("check").add_argument("code")
    m = sub.add_parser("mark")
    m.add_argument("code")
    m.add_argument("state", choices=["draft", "checked", "reviewed", "needs_fix", "blocked"])
    m.add_argument("--note", default="")
    q = sub.add_parser("queue")
    q.add_argument("--next", type=int, default=10)
    q.add_argument("--level")
    q.add_argument("--kind", choices=["chu_de", "chuyen_de"])
    sub.add_parser("status")
    sub.add_parser("site")
    a = ap.parse_args()
    if a.cmd == "build":
        cmd_build(a.code, a.force, a.allow_unapproved)
    elif a.cmd == "check":
        sys.exit(cmd_check(a.code))
    elif a.cmd == "mark":
        cmd_mark(a.code, a.state, a.note)
    elif a.cmd == "queue":
        cmd_queue(a.next, a.level, a.kind)
    elif a.cmd == "site":
        refresh_site()
    else:
        cmd_status()


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.exit(0)
