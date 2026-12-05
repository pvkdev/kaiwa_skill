#!/usr/bin/env python3
"""Sinh dữ liệu cho trang HuongDan.html của kịch bản video Kaiwa (bản tương đương trang làm video của bunpou_skill).

Trang nằm ở kaiwa_skill/planning/video_script/HuongDan.html, mở thẳng bằng trình duyệt (file://), không cần server.
Trình duyệt không đọc được file .md qua file:// nên dữ liệu được đóng gói thành .js:
    bai/_index.js                    danh sách mọi chặng đã có kịch bản + tổng hợp + guide + series
    bai/<mã>/_phu/data.js            kịch bản, text tùy chỉnh, bài giảng, nhật ký của một chặng

Dùng:
  py -X utf8 .agents/skills/kaiwa-video-script/scripts/video.py site         # dựng lại toàn bộ
`video.py check` và `video.py mark` tự gọi phần dựng cho chặng vừa đổi, nên thường không cần chạy lệnh trên.
Chỉ dùng thư viện chuẩn.
"""
import datetime
import json
import re
import sys
from pathlib import Path

import video  # cùng thư mục

OUT = video.OUT
VIDEO_DIR = video.PLAN / "video_script"
INDEX = OUT / "_index.js"
SERIES = VIDEO_DIR / "series.json"
VERSION = "1.0.0"
GROUPS = ["Sơ", "Trung", "Thượng", "Chuyên đề"]

H3_RE = re.compile(r"^### \d+\.\d+ (.+)$", re.M)
H2_RE = re.compile(r"^## 3\.\d+ (.+)$", re.M)


def payload(obj):
    return json.dumps(obj, ensure_ascii=False, indent=1).replace("</", "<\\/")


def read(p):
    return Path(p).read_text(encoding="utf-8", errors="replace") if Path(p).exists() else ""


def usages(kb, kind):
    """Các mẫu câu / cách nói trong kịch bản, dạng 'tên – nghĩa'."""
    out = []
    if kind == "chu_de":
        sec = re.search(r"^## 3\. .*?(?=^## \d+\. )", kb, re.M | re.S)
        for h in H3_RE.findall(sec.group(0) if sec else ""):
            out.append(h)
    else:
        out = H2_RE.findall(kb)
    res = []
    for h in out:
        name, _, mean = h.partition(": ")
        res.append(f"{name.strip()} – {mean.strip()}" if mean else name.strip())
    return res


def nhat_ky(code, meta):
    lines = [f"# Nhật ký {code}", ""]
    lines.append(f"- Trạng thái: **{meta.get('status', '?')}**")
    if meta.get("built_at"):
        lines.append(f"- Dựng khung: {meta['built_at']}")
    if meta.get("checked_at"):
        c = meta.get("check", {})
        lines.append(f"- Kiểm gần nhất: {meta['checked_at']} · {c.get('ja', '?')} câu Nhật · khoảng {c.get('words', '?')} chữ · {c.get('warnings', 0)} cảnh báo")
    lines.append(f"- Bài giảng nguồn: `{meta.get('lecture', '')}`")
    if meta.get("lecture_sha256"):
        lines.append(f"- SHA-256 bài giảng lúc dựng: `{meta['lecture_sha256']}`")
    if meta.get("kichban_sha256"):
        lines.append(f"- SHA-256 kịch bản lúc kiểm: `{meta['kichban_sha256']}`")
    hist = meta.get("history") or []
    lines += ["", "## Lịch sử trạng thái", ""]
    if not hist:
        lines.append("Chưa có.")
    for h in hist:
        lines.append(f"- {h.get('at', '')} – **{h.get('state', '')}**" + (f": {h['note']}" if h.get("note") else ""))
    return "\n".join(lines) + "\n"


def lesson_record(row):
    """Thông tin một chặng cho danh sách. None nếu chưa có kịch bản."""
    code = row["code"]
    d = video.out_dir(code)
    mp = d / "_phu" / "meta.json"
    kbp = d / f"KichBan_{code}.md"
    if not mp.exists() or not kbp.exists():
        return None
    meta = json.loads(mp.read_text(encoding="utf-8"))
    kind = "chuyen_de" if row["kind"] == "speak_japanese" else "chu_de"
    kb = read(kbp)
    mt = datetime.datetime.fromtimestamp(kbp.stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S")
    chk = meta.get("check") or {}
    level = row["level"] or meta.get("level") or ""
    return {
        "id": code,
        "mau": row["title"] or meta.get("title") or code,
        "mau_doc": row["title"] or code,
        "nghia": ("Chuyên đề Speak Japanese" if kind == "chuyen_de" else "Chủ đề") + f" cấp {level}",
        "cap_do": "Chuyên đề" if kind == "chuyen_de" else level,
        "cap": level,
        "loai": kind,
        "trang_thai": meta.get("status", "draft"),
        "cach_dung": usages(kb, kind),
        "so_vi_du": chk.get("ja", 0),
        "so_chu": chk.get("words", 0),
        "ngay_tao": (meta.get("built_at") or "")[:10],
        "kichban": f"KichBan_{code}.md",
        "thu_muc": d.relative_to(VIDEO_DIR).as_posix() if VIDEO_DIR in d.parents else f"bai/{code}",
        "kiem_tra": {"loi": 0, "canh_bao": chk.get("warnings", 0), "luc": (meta.get("checked_at") or "")[:16].replace("T", " "), "kichban_sua_luc": mt},
        "_meta": meta,
    }


def write_lesson(row, rec=None):
    rec = rec or lesson_record(row)
    if not rec:
        return None
    code = row["code"]
    d = video.out_dir(code)
    lec, _, _ = video.lecture_of(code)
    data = {
        "id": code,
        "kichban": read(d / f"KichBan_{code}.md"),
        "tuychinh": read(d / f"TuyChinh_{code}.txt") if (d / f"TuyChinh_{code}.txt").exists() else None,
        "baigiang": read(lec) if lec.exists() else None,
        "ghichu": nhat_ky(code, rec["_meta"]),
    }
    (d / "_phu").mkdir(parents=True, exist_ok=True)
    (d / "_phu" / "data.js").write_text(
        "// Sinh tự động bởi video.py site – KHÔNG sửa tay.\n"
        "(window.KAIWA_LESSON = window.KAIWA_LESSON || {})[" + json.dumps(code) + "] = " + payload(data) + ";\n", encoding="utf-8")
    return rec


def write_index(recs=None, summary=None):
    rows = video.stages()
    if recs is None:
        recs = {}
        for i, r in enumerate(rows):
            rec = lesson_record(r)
            if rec:
                recs[r["code"]] = rec
    order = {r["code"]: i for i, r in enumerate(rows)}
    lessons = []
    for code, rec in recs.items():
        x = {k: v for k, v in rec.items() if k != "_meta"}
        x["thu_tu"] = order.get(code, 9999)
        lessons.append(x)
    lessons.sort(key=lambda x: x["thu_tu"])
    newest = max(lessons, key=lambda x: x["kiem_tra"]["kichban_sua_luc"], default=None)
    nguon = {g: {"tong": 0, "da_co_output": 0, "chua_chay": 0, "dang_chay": 0, "loi": 0} for g in GROUPS}
    for r in rows:
        lec, kind, ok = video.lecture_of(r["code"])
        g = "Chuyên đề" if r["kind"] == "speak_japanese" else r["level"]
        if g not in nguon or not ok:
            continue
        nguon[g]["tong"] += 1
        if r["code"] in recs:
            nguon[g]["da_co_output"] += 1
            if recs[r["code"]]["trang_thai"] in ("draft", "needs_fix"):
                nguon[g]["dang_chay"] += 1
        else:
            nguon[g]["chua_chay"] += 1
    series = {}
    if SERIES.exists():
        try:
            series = {k: v for k, v in json.loads(SERIES.read_text(encoding="utf-8")).items() if not k.startswith("_")}
        except json.JSONDecodeError:
            pass
    index = {
        "phien_ban": VERSION,
        "dung_luc": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "moi_nhat": newest["id"] if newest else "",
        "moi_nhat_luc": newest["kiem_tra"]["kichban_sua_luc"] if newest else "",
        "chua_co_du_lieu": [],
        "nguon": nguon,
        "series": series,
        "guide": read(video.GUIDE),
        "bai": lessons,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    INDEX.write_text("// Sinh tự động bởi video.py site – KHÔNG sửa tay. Danh sách chặng cho HuongDan.html.\n"
                     "window.KAIWA_INDEX = " + payload(index) + ";\n", encoding="utf-8")
    return len(lessons)


def build_all():
    rows = video.stages()
    recs = {}
    for r in rows:
        rec = write_lesson(r)
        if rec:
            recs[r["code"]] = rec
    n = write_index(recs)
    return n


def refresh(code):
    """Cập nhật data.js của một chặng và danh sách. Gọi sau check/mark; lỗi không làm hỏng lệnh gọi."""
    try:
        row = next((r for r in video.stages() if r["code"] == code), None)
        if row:
            write_lesson(row)
            write_index()
    except Exception as e:  # trang chỉ là công cụ xem, không chặn công việc chính
        print(f"CẢNH BÁO  chưa cập nhật được HuongDan.html: {e}")


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    n = build_all()
    print(f"Đã dựng {INDEX.relative_to(video.ROOT).as_posix()} – {n} chặng. Tải lại HuongDan.html (F5) để xem.")
