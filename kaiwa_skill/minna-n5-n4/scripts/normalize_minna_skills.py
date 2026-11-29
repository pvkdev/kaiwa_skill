"""Project captured VNJPClub activity DOM and public reveals into local preview data."""
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup

from normalize_speaking_reading import speech


ROOT = Path(__file__).resolve().parents[1]
FAMILIES = ("shadowing", "conversation", "listening", "short_reading", "long_reading", "assessment")
EXERCISES = {
    "listening": (".ml-item[data-ml-item]", "data-ml-item", "ml"),
    "short_reading": (".mx-item[data-mx-item]", "data-mx-item", "mx"),
    "long_reading": (".mtp-q[data-mtp-q]", "data-mtp-q", "mtp"),
    "assessment": (".mt-item[data-item]", "data-item", "mt"),
}


def load(path):
    return json.loads(path.read_bytes())


def soup(html):
    doc = BeautifulSoup(html or "", "html.parser")
    for node in doc.select("rt,rp,svg,script,style"):
        node.decompose()
    return doc


def text(node):
    if node is None:
        return ""
    return " ".join(node.get_text().split())


def pick(node, selectors):
    return text(node.select_one(selectors))


def public_media(raw, source_url):
    if not raw:
        return None
    url = urljoin(source_url, raw)
    host = urlsplit(url)
    if host.scheme != "https" or not (host.hostname == "vnjpclub.com"
                                      or (host.hostname or "").endswith(".vnjpclub.com")):
        return None
    return url


def media(node, tracks, url):
    source = public_media(tracks.get(node.get("data-track")), url)
    raw = node.get("data-t")
    times = [float(value) for value in raw.split(",")] if raw else None
    if times and (len(times) != 2 or not 0 <= times[0] < times[1]):
        raise ValueError(f"Invalid audio clip for {node.get('id')}")
    return {"source_url": source, "clip_seconds": times, "tts_key": node.get("data-tts-key") or node.get("data-a")}


def images(node, url):
    result = []
    for image in node.select("img"):
        source = public_media(image.get("src") or image.get("data-src"), url)
        if source:
            result.append({"url": source, "alt": image.get("alt", "")})
    return result


def reading(doc, prefix, tracks, url):
    selector = ".mx-para" if prefix == "mx" else ".mtp-unit"
    result = []
    def paragraph(block):
        detail = media(block, tracks, url)
        player = block.select_one(f".{prefix}-play[data-a]")
        if player and not detail["tts_key"]:
            detail["tts_key"] = player.get("data-a")
        return {"ja": pick(block, f".{prefix}-ja"), "vi": pick(block, f".{prefix}-vi"),
                "media": detail}

    for unit in doc.select(selector):
        if table := unit.select_one("table"):
            rows = [
                [{**paragraph(cell), "heading": cell.name == "th",
                  "colspan": cell.get("colspan", 1), "rowspan": cell.get("rowspan", 1)}
                 for cell in row.find_all(["td", "th"], recursive=False)]
                for row in table.select("tr")
            ]
            result.append({"table": rows, "media": media(unit, tracks, url)})
        else:
            content = paragraph(unit)
            if content["ja"] or content["vi"]:
                result.append(content)
    return result


def choices(item, prefix):
    selectors = {
        "ml": ".ml-opt[data-k]", "mx": ".mx-opt[data-k]",
        "mtp": ".mtp-opt[data-i]", "mt": ".mt-opt[data-option]",
    }
    result = []
    for button in item.select(selectors[prefix]):
        code = button.get("data-k", button.get("data-i", button.get("data-option")))
        label = pick(button, f".{prefix}-opt-t") or text(button) or code
        result.append({"id": code, "text": label})
    return result


def question(item, item_id, prefix, reveal, tracks, url):
    prompt = pick(item, f".{prefix}-ask, .{prefix}-q-text")
    if prefix == "mt":
        turns = item.select(".mt-q-body .mt-line")
        if turns:
            prompt = "\n".join(
                " ".join(filter(None, (pick(turn, ".mt-who"), pick(turn, ".mt-line-ja"))))
                for turn in turns
            )
        prompt = prompt or pick(item, ".mt-q-body")
    source = reveal.get(item_id, {})
    live_script = item.select_one(".ml-script-body")
    details = soup(source.get("reveal_html") or (str(live_script) if live_script else ""))
    explanation = soup(source.get("explanation_html", ""))
    script = []
    if prefix == "ml":
        for line in details.select(".ml-line"):
            ja, vi = pick(line, ".ml-ja"), pick(line, ".ml-vi")
            if ja or vi:
                script.append({"source_id": line.get("data-ml-line"), "ja": ja, "vi": vi,
                               "speaker": line.get("data-sp"), "media": media(line, tracks, url)})
        for lines in details.select(".ml-lines"):
            lines.decompose()
    answer_groups = item.select(f"[data-{prefix}-blank]")
    classes = item.get("class", [])
    return {
        "source_id": item_id, "prompt": prompt or pick(item, f".{prefix}-label, .{prefix}-q-n"),
        "example": f"{prefix}-item--ex" in classes or "is-example" in classes,
        "choices": choices(item, prefix),
        "choice_groups": [choices(group, prefix) for group in answer_groups] if len(answer_groups) > 1 else [],
        "answer": source.get("answer"),
        "script": script,
        "reveal": explanation_text(details),
        "explanation": explanation_text(explanation),
        "media": media(item, tracks, url),
        "images": images(item, url),
    }


def explanation_text(doc):
    for block in doc.select("br, p, div, li"):
        block.append("\n")
    return "\n".join(part.strip() for part in doc.get_text().splitlines() if part.strip())


def activities(snap, family, data, reveal):
    selector, id_attr, prefix = EXERCISES[family]
    tracks = data.get(f"data-{prefix}-tracks", "{}")
    tracks = json.loads(tracks)
    groups = []
    paragraphs = []
    seen = set()
    for section in snap["sections"]:
        doc = soup(section["html"])
        if family in {"short_reading", "long_reading"}:
            paragraphs.extend(reading(doc, prefix, tracks, snap["url"]))
        group_selector = {"listening": ".ml-sec", "long_reading": ".mtp-qgroup"}.get(family)
        scopes = [*doc.select(group_selector), doc] if group_selector else [doc]
        for scope in scopes:
            items = []
            item_images = set()
            for item in scope.select(selector):
                if item[id_attr] not in seen:
                    question_data = question(item, item[id_attr], prefix, reveal, tracks, snap["url"])
                    items.append(question_data)
                    item_images.update(image["url"] for image in question_data["images"])
                    seen.add(item[id_attr])
            if items:
                heading = pick(scope, f".{prefix}-sec-h")
                illustrations = [image for image in images(scope, snap["url"])
                                 if image["url"] not in item_images]
                groups.append({"title": heading, "items": items, "images": illustrations})
    if not groups and not paragraphs:
        raise ValueError("No activity text or questions")
    return {"groups": groups, "paragraphs": paragraphs}


def normalize(number, row):
    result = {}
    for family in FAMILIES:
        entry = row.get(family, {})
        if entry.get("state") != "captured":
            continue
        path = ROOT / entry["snapshot"]
        if not path.exists():
            continue
        snap = load(path)
        if snap["lesson"] != number or snap["family"] != family:
            raise ValueError(f"Unexpected snapshot identity: {path}")
        data = snap["media_context"]
        try:
            if family in ("shadowing", "conversation"):
                prefix = "mr" if family == "shadowing" else "mk"
                tracks = json.loads(data.get(f"data-{prefix}-tracks", "{}"))
                content = {"sections": [speech(soup(s["html"]), s["id"], family, tracks)
                                        for s in snap["sections"]]}
            else:
                answer_path = path.with_suffix(".reveal.json")
                reveal = load(answer_path).get("items", {}) if answer_path.exists() else {}
                content = activities(snap, family, data, reveal)
            result[family] = {"source_url": snap["url"], "source_snapshot": entry["snapshot"], **content}
        except (KeyError, ValueError) as exc:
            print(f"Bài {number:02} {family}: {exc}")
    return result


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    ledger_path = ROOT / "reports/crawl-coverage.json"
    ledger = load(ledger_path)
    for path in sorted((ROOT / "exports/minna-skills").glob("worker-*/coverage.json")):
        for number, row in load(path).items():
            ledger.setdefault(number, {}).update(row)
    counts = Counter()
    coverage = {}
    for number in range(1, 51):
        row = ledger.get(str(number), {})
        skills = normalize(number, row)
        if skills:
            write(ROOT / f"normalized/lesson-{number:02}/skills.json", skills)
        counts.update(skills.keys())
        statuses = {}
        for family in FAMILIES:
            entry = row.get(family, {})
            status = entry.get("state", "pending")
            if status == "captured" and family not in skills:
                status = "capture_needs_review"
            if entry.get("reason", "").startswith("Access check"):
                status = "access_check"
            source = skills.get(family, {})
            items = [item for group in source.get("groups", []) for item in group["items"]]
            turns = [turn for section in source.get("sections", []) for turn in section["turns"]]
            scripts = [line for item in items for line in item["script"]]
            statuses[family] = {
                "status": status, "reason": entry.get("reason"), "http_status": entry.get("http_status"),
                "retry_after": entry.get("retry_after"), "reveal": entry.get("reveal"),
                "source_url": entry.get("url") or entry.get("attempted_url"),
                "questions": sum(not item["example"] for item in items),
                "answers": sum(not item["example"] and item["answer"] not in (None, "") for item in items),
                "script_lines": len(scripts), "turns": len(turns),
                "audio_clips": sum(bool(item["media"]["source_url"] and item["media"]["clip_seconds"])
                                   for item in [*items, *turns, *scripts, *source.get("paragraphs", [])]),
            }
        coverage[f"{number:02}"] = statuses
    write(ledger_path, ledger)
    write(ROOT / "reports/skills-coverage.json", {
        "normalized_pages": dict(counts),
        "lessons_with_data": sum(any(f["status"] == "captured" for f in row.values()) for row in coverage.values()),
        "lessons": coverage,
    })
    print(dict(counts))


if __name__ == "__main__":
    main()
