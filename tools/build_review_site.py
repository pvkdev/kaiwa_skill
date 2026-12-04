"""Compile the Kaiwa roadmap or publish reviewed lectures to the offline reader."""
import argparse
import hashlib
import json
from pathlib import Path

import roadmap_v6 as roadmap
from roadmap_v14 import COURSE_SCRIPT, html as render_course, write as write_html

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs"
PLANNING = ROOT / "kaiwa_skill/planning"


def reviewed_lecture(stage, markdown):
    code = stage["code"]
    if stage["stage_kind"] == "topic":
        directory = PLANNING / "topic_lecture/topics" / code
        record = roadmap.read(directory / "status.json")
        approved = record["code"] == code and record["state"] == "approved"
        expected_hash = record["bai_giang_sha256"]
    elif stage["stage_kind"] == "speak_japanese":
        directory = PLANNING / "specialty_lecture/pilot" / code
        record = roadmap.read(directory / "sources.json")
        approved = record["key"] == code and record["status"] == "reviewed"
        expected_hash = record["inputs"]["bai_giang_sha256"]
    else:
        raise ValueError(f"{code}: unknown stage kind {stage['stage_kind']}")

    if not approved or record["stage_uid"] != stage["uid"]:
        raise ValueError(f"{code}: lecture lacks approval for this stage")
    raw = (directory / "bai-giang.md").read_bytes()
    hashes = {hashlib.sha256(content).hexdigest() for content in (raw, raw.replace(b"\r\n", b"\n"))}
    if expected_hash not in hashes:
        raise ValueError(f"{code}: lecture text changed after approval")
    heading, _, body = raw.decode("utf-8-sig").partition("\n")
    if not heading.startswith("# ") or not heading[2:].strip() or not body.strip():
        raise ValueError(f"{code}: missing lecture title or body")

    tokens = markdown.parse(body)
    for token in tokens:
        if token.type == "heading_open" and token.tag == "h5":
            token.attrSet("lang", "ja")
        elif token.type == "heading_open" and token.tag == "h6":
            token.attrSet("lang", "vi")
            token.attrSet("class", "vi")
    return {
        "id": stage["uid"] + "-lecture",
        "type": "knowledge",
        "title_vi": heading[2:].strip(),
        "data": {"body_html": markdown.renderer.render(tokens, markdown.options, {})},
    }


def publish_lectures():
    """Update the existing course snapshot, including its V12 and V13 materials."""
    from markdown_it import MarkdownIt

    page = OUTPUT / "index.html"
    original = page.read_bytes()
    match = COURSE_SCRIPT.search(original.decode("utf-8-sig"))
    if not match:
        raise ValueError("Published roadmap is missing its course data")
    course = json.loads(match.group(1))
    markdown = MarkdownIt("commonmark", {"html": False}).disable("image").enable("table")
    for stage in course["stages"]:
        stage["lecture"] = reviewed_lecture(stage, markdown)
        if not any(item["type"] == "stage_lecture" for item in stage["order"]):
            stage["order"].insert(0, {"type": "stage_lecture"})
    template = (ROOT / "tools/review_site.html").read_text("utf8")
    updated = render_course(template, course)
    if page.read_bytes() != original:
        raise RuntimeError("Roadmap changed during compilation. Rerun on the latest snapshot.")
    write_html(page, updated)
    print(f"Published {len(course['stages'])} reviewed lectures → docs/index.html")


KAIWA_AI = PLANNING / "kaiwa_ai" / "stages"
KAIWA_AI_CONTRACT = ROOT / "kaiwa_skill/contracts/harumii-kaiwa-ai/v1"


def kaiwa_ai_payload():
    """Read Kaiwa AI scenarios (checked or reviewed) that still pass the exchange contract."""
    import re
    import sys
    sys.path.insert(0, str(KAIWA_AI_CONTRACT))
    import validate as contract
    blocks = re.findall(r"### 6\.\d [^\n]*\n\n```text\n(.*?)```",
                        (KAIWA_AI_CONTRACT / "CONTRACT.md").read_text("utf8"), re.S)
    modes = {"real": blocks[0].strip(), "practice": blocks[1].strip()}
    by_uid, skipped = {}, []
    for meta_path in sorted(KAIWA_AI.glob("*/_phu/meta.json")):
        folder = meta_path.parents[1]
        meta = json.loads(meta_path.read_text("utf8"))
        scenarios = folder / "scenarios.json"
        if meta.get("status") not in ("checked", "reviewed") or not scenarios.exists():
            continue
        raw = scenarios.read_bytes()
        doc = json.loads(raw.decode("utf8"))
        info = {"stage_uid": doc["stage"]["stage_uid"], "revision": doc["revision"],
                "display_code": doc["stage"]["display_code"], "entry_count": len(doc["entries"])}
        errors = [e for e in contract.check_stage(raw, info, doc["course_id"]) if not e.startswith("(bỏ qua")]
        if errors:
            skipped.append(f"{folder.name}: {errors[0]}")
            continue
        by_uid[doc["stage"]["stage_uid"]] = {
            "status": meta["status"], "revision": doc["revision"],
            "entries": [{"id": e["id"], "scope": e["scope"], "event_id": e["event_id"],
                         "default_mode": e["default_mode"], "character": e["character"],
                         "learner_view": e["learner_view"], "prompt_vi": e["prompt"]["prompt_vi"]}
                        for e in doc["entries"]]}
    return modes, by_uid, skipped


def publish_kaiwa_ai():
    """Embed checked/reviewed Kaiwa AI scenarios into the current docs/index.html."""
    page = OUTPUT / "index.html"
    original = page.read_bytes()
    match = COURSE_SCRIPT.search(original.decode("utf-8-sig"))
    if not match:
        raise ValueError("Published roadmap is missing its course data")
    course = json.loads(match.group(1))
    modes, by_uid, skipped = kaiwa_ai_payload()
    course["kaiwa_ai_modes"] = modes
    shown = 0
    for stage in course["stages"]:
        if stage["uid"] in by_uid:
            stage["kaiwa_ai"] = by_uid[stage["uid"]]
            shown += 1
        else:
            stage.pop("kaiwa_ai", None)
    template = (ROOT / "tools/review_site.html").read_text("utf8")
    updated = render_course(template, course)
    if page.read_bytes() != original:
        raise RuntimeError("Roadmap changed during compilation. Rerun on the latest snapshot.")
    write_html(page, updated)
    reviewed = sum(1 for v in by_uid.values() if v["status"] == "reviewed")
    print(f"Kaiwa AI: {shown} chặng ({reviewed} reviewed, {shown - reviewed} checked) → docs/index.html")
    for s in skipped:
        print("BỎ QUA " + s)


def build_v8(source):
    entries = []
    for stage in roadmap.rows(source):
        data = stage["v6"]
        entries.append({
            "uid": stage["uid"], "code": stage["display_code"], "level": stage["level"],
            "number": stage["level_order"], "title": stage["title"],
            "cluster": stage["cluster_title"], "cluster_id": stage["cluster_id"],
            "objective": stage["objective"], "events": stage["events"], "situations": stage["situations"],
            "vocabulary": data["decision"]["vocabulary_topics"], "selections": [],
            "order": data["learning_order"], "shadowing": data["shadowing"],
        })
    payload = {"version": "8.0", "stages": entries, "content": {}, "branches": roadmap.BRANCH}
    directory = source.parent
    (directory / "learner.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf8", newline="\n")
    template = (ROOT / "tools/review_site.html").read_text("utf8")
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = template.replace("__COURSE_DATA__", encoded)
    for path in (directory / "ROADMAP.html", OUTPUT / "index.html"):
        path.write_text(html, encoding="utf8", newline="\n")


def build():
    pointer = roadmap.read(ROOT / "kaiwa_skill/planning/CURRENT_ROADMAP.json")
    if pointer["version"] == "10.0":
        from roadmap_v10 import build as build_v10
        build_v10(publish=True)
        return
    if pointer["version"] == "9.2":
        from roadmap_v9_2 import build as build_v9_2
        build_v9_2(publish=True)
        return
    if pointer["version"] == "9.1":
        from roadmap_v9_1 import build as build_v9_1
        build_v9_1(publish=True)
        return
    if pointer["version"] == "9.0":
        from roadmap_v9 import build as build_v9
        build_v9(publish=True)
        return
    if pointer["version"] == "8.0":
        build_v8(ROOT / pointer["roadmap"])
        return
    if pointer['version'] == '7.0':
        from roadmap_v7 import build as build_v7
        build_v7(publish=True)
        return
    if pointer['version'] in ('6.4', '6.5'):
        from roadmap_topic_shadowing import build as build_topic
        build_topic(pointer['version'], publish=True)
        return
    source = ROOT / pointer["roadmap"]
    stages = roadmap.rows(source)
    directory = source.parent
    rendered = {}
    entries = []
    for stage in stages:
        data = stage["v6"]
        decision = data["decision"]
        selections = []
        manifest_path = directory / "stages" / stage["display_code"] / "manifest.json"
        manifest = roadmap.read(manifest_path) if decision and decision["selections"] else {"materials": []}
        records = {m["file"]: m for m in manifest["materials"]}
        for selection in decision["selections"] if decision else []:
            raw = (directory / selection["material_path"]).read_bytes()
            # A local manifest pins the bytes that were copied from the books.
            record = records[Path(selection["material_path"]).name]
            if hashlib.sha256(raw).hexdigest() != record["sha256"]:
                raise ValueError("Source snapshot changed: " + selection["material_path"])
            html = roadmap.render_excerpt(raw, selection)
            key = hashlib.sha256(html.encode("utf8")).hexdigest()
            rendered[key] = html
            selections.append({
                "book_id": selection["book_id"],
                "pack_id": selection["pack_id"],
                "title": roadmap.learner_title(selection),
                "kind": selection["kind"],
                "support": selection.get("pack_scope") == "educational_support",
                "content_key": key,
                "provenance": {
                    key: selection.get(key) for key in (
                        "book_title", "title_ja", "path", "unit_id", "start_line", "end_line",
                        "extra_parts", "boundary", "audio", "audio_note", "source_quality_note",
                        "fit_vi", "difficulty_vi", "situation_ids"
                    ) if selection.get(key) is not None
                }
            })
        entries.append({
            "uid": stage["uid"], "code": stage["display_code"], "level": stage["level"],
            "number": stage["level_order"], "title": stage["title"],
            "cluster": stage["cluster_title"], "cluster_id": stage["cluster_id"],
            "objective": stage["objective"], "events": stage["events"],
            "situations": stage["situations"],
            "vocabulary": decision["vocabulary_topics"] if decision else [],
            "selections": selections, "order": data["learning_order"]
        })
    payload = {
        "version": pointer["version"],
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "stages": entries, "content": rendered, "branches": roadmap.BRANCH
    }
    template = (ROOT / "tools/review_site.html").read_text("utf8")
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    if template.count("__COURSE_DATA__") != 1:
        raise ValueError("The reader template must contain one data placeholder.")
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / "index.html").write_text(template.replace("__COURSE_DATA__", encoded),
                                      encoding="utf8", newline="\n")
    (OUTPUT / ".nojekyll").touch()
    print(f"{len(stages)} stages, {sum(len(s['selections']) for s in entries)} source placements, "
          f"{len(rendered)} deduplicated readings → docs/index.html")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lectures", action="store_true",
                        help="add reviewed topic and specialty lectures to the current docs/index.html")
    parser.add_argument("--kaiwa-ai", action="store_true",
                        help="add checked/reviewed Kaiwa AI scenarios to the current docs/index.html")
    args = parser.parse_args()
    if args.lectures or args.kaiwa_ai:
        if args.lectures:
            publish_lectures()
        if args.kaiwa_ai:
            publish_kaiwa_ai()
    else:
        build()
