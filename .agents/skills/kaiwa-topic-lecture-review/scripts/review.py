#!/usr/bin/env python3
"""Công cụ cho skill kaiwa-topic-lecture-review.

Từ gốc repo:
  py -X utf8 .agents/skills/kaiwa-topic-lecture-review/scripts/review.py scan T-002
  py -X utf8 .agents/skills/kaiwa-topic-lecture-review/scripts/review.py validate T-002
  py -X utf8 .agents/skills/kaiwa-topic-lecture-review/scripts/review.py summary [T-002 S-011 ...]

Dùng chung đường dẫn và bộ đọc dữ liệu với kaiwa-topic-lecture/scripts/lecture.py.
Gợi ý của scan chỉ để người rà nhìn kỹ; chỉ loại "câu không thuộc hội thoại của tình huống" là kiểm chắc.
"""
import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
LECTURE = HERE.parents[2] / "kaiwa-topic-lecture" / "scripts" / "lecture.py"
spec = importlib.util.spec_from_file_location("lecture", LECTURE)
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)

SKILL = "kaiwa-topic-lecture-review"
SEVERITIES = ("lech", "nen_xem", "ghi_chu")
JA_RUN = re.compile(r"[぀-ヿ一-鿿]{2,}")


def read_lecture(code):
    md = L.lecture_dir(code) / "bai-giang.md"
    if not md.exists():
        L.die(f"Chưa có {L.rel(md)}")
    return md, md.read_text(encoding="utf-8")


def section(text, name):
    m = re.search(rf"^## {re.escape(name)}\s*$", text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    n = re.search(r"^## ", rest, re.M)
    return rest[: n.start()] if n else rest


def stem(token):
    """Phần đầu đủ nhận diện mẫu dù đã chia: てしまう → てしま, ずに → ず."""
    return token[: max(1, len(token) - 1)] if len(token) <= 3 else token[:3]


# ---------- scan ----------

def cmd_scan(code):
    stage = L.load_stage(code)
    _, dialogues = L.load_v11(code)
    md_path, text = read_lecture(code)
    doc = L.parse(text)
    hints_sure, hints = [], []

    print(f"# {code} · {stage['level']} · {stage['title']}")
    print(f"Mục tiêu: {stage.get('objective', '')}")
    for k in stage.get("knowledge_focus") or []:
        print(f"- trọng tâm: {k}")
    print("Sự kiện: " + " · ".join(e["name"] for e in stage["events"]))
    if stage.get("coverage_note"):
        print(f"Phạm vi (coverage_note): {stage['coverage_note']}")

    print("\n## Tên tình huống: V10 | bài")
    sits = doc["situations"]
    num = {s["id"]: i for i, s in enumerate(stage["situations"], 1)}
    for i, s in enumerate(stage["situations"], 1):
        mine = sits[i - 1]["title"] if i - 1 < len(sits) else "(thiếu)"
        cont = ", ".join(str(num.get(c, c)) for c in s.get("continues_from", []))
        print(f"{i:>2}. [{s['branch']}{' · nối tiếp ' + cont if cont else ''}] {s['title']} | {mine}")

    # A. câu Nhật trong tình huống N phải thuộc hội thoại của tình huống N (kiểm chắc)
    uids = [s["uid"] for s in stage["situations"]]
    by_uid = {}
    for d in dialogues:
        by_uid.setdefault(d["situation_uid"], []).append(d)
    cur = None
    sec_start = text.find("## Các tình huống có thể gặp")
    for no, line in enumerate(text.splitlines(), 1):
        if sec_start < 0 or text.count("\n", 0, sec_start) + 1 > no:
            continue
        if line.startswith("## ") and not line.startswith("## Các tình huống"):
            cur = None
            continue
        m = re.match(r"^\*\*(\d+)\.", line.strip())
        if m:
            cur = int(m.group(1))
            continue
        if line.startswith("##### ") and cur and cur <= len(uids):
            ja = L.norm(line[6:])
            turns = [t for d in by_uid.get(uids[cur - 1], []) for t in d["turns"]]
            if not any(ja in L.norm(t["ja"]) for t in turns):
                hints_sure.append(f"dòng {no}: câu ở tình huống {cur} không thuộc hội thoại của tình huống này: {line[6:]}")

    # B. câu ví dụ có chứa mẫu đang giảng không (gợi ý)
    for g in doc["grammar_h3"]:
        head = g["heading"].split(":")[0]
        tokens = re.findall(r"[぀-ヿ一-鿿]+", head)
        if not tokens:
            continue
        for line in g["body"]:
            if line.startswith("##### "):
                ex = line[6:]
                if not any(stem(t) in ex for t in tokens):
                    hints.append(f"mẫu '{head}': ví dụ không thấy dấu hiệu của mẫu, xem có minh họa đúng không: {ex}")

    # C. cảnh báo nội dung của lecture.py check (tổng kết, tuyệt đối hóa, bản dịch lệch nhau, nguồn)
    _, _, warns, _ = L.run_check(code)
    keys = ("Tổng kết nhắc", "tuyệt đối hóa", "bản dịch", "supports_vi", "lưu ý thực tế")
    for w in warns:
        if any(k in w for k in keys):
            hints.append(f"(từ check) {w}")

    # D. lưu ý thực tế và nguồn
    src_path = L.lecture_dir(code) / "sources.json"
    src = json.loads(src_path.read_text(encoding="utf-8")) if src_path.exists() else {}
    notes_md = section(text, "Lưu ý thực tế")
    for p in src.get("practical_notes", []):
        for s in p.get("sources", []):
            hints.append(f"mở nguồn của lưu ý '{p.get('point')}' và kiểm trang có xác nhận đúng câu trong bài không: {s.get('url')}")
    if notes_md and re.search(r"[Tt]rong (cuộc trao đổi|tình huống|cảnh) (này|trên)|[Nn]ối tiếp tình huống", notes_md):
        hints.append("mục Lưu ý thực tế có vẻ kể lại diễn biến tình huống; lưu ý phải là điều ngoài đời")
    if not notes_md:
        hints.append("bài không có mục Lưu ý thực tế; xem chủ đề có điều gì thật sự cần lưu ý không")

    # E. số nhóm tình huống so với số sự kiện
    h3 = re.findall(r"^### ", section(text, "Các tình huống có thể gặp"), re.M)
    if len(h3) != len(stage["events"]):
        hints.append(f"mục tình huống có {len(h3)} nhóm, V10 có {len(stage['events'])} sự kiện")

    # F. bài đổi sau lần trace
    if src and src.get("inputs", {}).get("bai_giang_sha256") != L.sha256(md_path):
        hints_sure.append("bai-giang.md đã đổi sau lần trace; người viết cần chạy lại trace/check")

    print("\n## Gợi ý kiểm chắc")
    print("\n".join(f"- {h}" for h in hints_sure) or "- (không có)")
    print("\n## Gợi ý cần nhìn kỹ (có thể báo nhầm)")
    print("\n".join(f"- {h}" for h in hints) or "- (không có)")


# ---------- validate ----------

def load_review(code):
    p = L.lecture_dir(code) / "review.json"
    if not p.exists():
        return p, None
    return p, json.loads(p.read_text(encoding="utf-8"))


def validate(code, quiet=False):
    md_path, text = read_lecture(code)
    lines = text.splitlines()
    p, r = load_review(code)
    E, W = [], []
    if r is None:
        E.append(f"chưa có {L.rel(p)}")
    else:
        for k in ("code", "skill", "reviewed_on", "reviewer", "independence", "bai_giang_sha256", "verdict", "checked", "findings"):
            if k not in r:
                E.append(f"thiếu trường {k}")
        if r.get("code") != code:
            E.append("code không khớp thư mục")
        for q in ("q1", "q2", "q3", "q4", "q5"):
            if not str(r.get("checked", {}).get(q, "")).strip():
                E.append(f"checked.{q} trống")
        ids = set()
        for f in r.get("findings", []):
            fid = f.get("id", "?")
            if fid in ids:
                E.append(f"{fid}: trùng id")
            ids.add(fid)
            if f.get("question") not in (1, 2, 3, 4, 5):
                E.append(f"{fid}: question phải là 1–5")
            if f.get("severity") not in SEVERITIES:
                E.append(f"{fid}: severity phải là {', '.join(SEVERITIES)}")
            for k in ("issue_vi", "suggest_vi"):
                if not str(f.get(k, "")).strip() and not (k == "suggest_vi" and f.get("severity") == "ghi_chu"):
                    E.append(f"{fid}: thiếu {k}")
            ln = f.get("line")
            if ln is not None:
                if not isinstance(ln, int) or not 1 <= ln <= len(lines):
                    E.append(f"{fid}: line ngoài phạm vi bài")
                elif f.get("excerpt") and L.norm(f["excerpt"]) not in L.norm("\n".join(lines[max(0, ln - 3): ln + 2])):
                    W.append(f"{fid}: excerpt không thấy quanh dòng {ln}")
        has_lech = any(f.get("severity") == "lech" for f in r.get("findings", []))
        if r.get("verdict") not in ("dat", "can_sua"):
            E.append("verdict phải là dat hoặc can_sua")
        elif (r["verdict"] == "can_sua") != has_lech:
            E.append("verdict không khớp: can_sua khi và chỉ khi có phát hiện mức lech")
        if r.get("bai_giang_sha256") != L.sha256(md_path):
            W.append("bài đã đổi sau lần rà; cần rà lại")
        if str(r.get("independence", "")).strip().startswith("cùng"):
            W.append("review chưa độc lập (cùng tác nhân hoặc cùng phiên với người viết)")
    if not quiet:
        for e in E:
            print(f"LỖI  {e}")
        for w in W:
            print(f"CẢNH BÁO  {w}")
        print(f"{code}: " + ("review hợp lệ" if not E else f"review chưa hợp lệ, {len(E)} lỗi") + f" · {len(W)} cảnh báo")
    return r, E, W


# ---------- summary ----------

LABEL = {"lech": "Lệch", "nen_xem": "Nên xem", "ghi_chu": "Ghi chú"}
QNAME = {1: "Bám chủ đề", 2: "Mẫu ngữ pháp", 3: "Lưu ý thực tế", 4: "Tình huống", 5: "Tổng kết, nhất quán"}


def cmd_summary(codes):
    if not codes:
        found = {p.parent.name for d in (L.TOPICS, L.PILOT) for p in d.glob("*/review.json")}
        order = [r["display_code"] for r in L.all_topics()]
        codes = [c for c in order if c in found]
    rows, blocks = [], []
    for code in codes:
        r, E, W = validate(code, quiet=True)
        if r is None:
            rows.append(f"| {code} | chưa rà | | | | |")
            continue
        c = {s: sum(1 for f in r["findings"] if f["severity"] == s) for s in SEVERITIES}
        state = "đạt" if r["verdict"] == "dat" else "cần sửa"
        flags = []
        if any("đã đổi" in w for w in W):
            flags.append("bài đã đổi sau lần rà")
        if any("chưa độc lập" in w for w in W):
            flags.append("chưa độc lập")
        if E:
            flags.append(f"review lỗi: {len(E)}")
        rows.append(f"| {code} | {state} | {c['lech']} | {c['nen_xem']} | {c['ghi_chu']} | {'; '.join(flags)} |")
        b = [f"## {code}", "", f"Rà ngày {r['reviewed_on']} · {r['reviewer']} · {r['independence']}", ""]
        for f in sorted(r["findings"], key=lambda f: (SEVERITIES.index(f["severity"]), f.get("line") or 0)):
            loc = f" (dòng {f['line']})" if f.get("line") else ""
            b.append(f"- **{LABEL[f['severity']]} · {QNAME[f['question']]}{loc}:** {f['issue_vi']}"
                     + (f" Gợi ý: {f['suggest_vi']}" if f.get("suggest_vi") else ""))
        if not r["findings"]:
            b.append("- Không có phát hiện.")
        blocks.append("\n".join(b))
    out = ["# Tổng hợp rà bài giảng chủ đề", "",
           "| Chủ đề | Kết quả | Lệch | Nên xem | Ghi chú | Lưu ý |",
           "|---|---|---|---|---|---|", *rows, "", *("\n\n".join(blocks).splitlines())]
    path = L.BASE / "REVIEW_SUMMARY.md"
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[:4 + len(rows)]))
    print(f"\nĐã ghi {L.rel(path)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("scan").add_argument("code")
    sub.add_parser("validate").add_argument("code")
    sub.add_parser("summary").add_argument("codes", nargs="*")
    a = ap.parse_args()
    if a.cmd == "scan":
        cmd_scan(a.code)
    elif a.cmd == "validate":
        _, E, _ = validate(a.code)
        sys.exit(1 if E else 0)
    else:
        cmd_summary(a.codes)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.exit(0)
