"""Build the portable Minna viewer from the mapped curriculum and roadmap drafts."""
import argparse
import base64
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from zipfile import ZipFile

import mistune

from grammar_upload import parse

ROOT = Path(__file__).resolve().parents[1]
RELEASE = ROOT / "exports/minna-batch/r0003"
GRAMMAR = ROOT / "authored/grammar-upload"
TEMPLATE = Path(__file__).with_name("roadmap_viewer.template.html")
OUTPUT = ROOT / "lo-trinh-minna.html"
SKILL_NODES = {
    "shadowing": "shadowing", "listening": "listening", "short_reading": "short_reading",
    "long_reading": "long_reading", "renshuu_c": "conversation", "kaiwa": "conversation",
    "assessment": "assessment",
}


def load(z, name):
    return json.loads(z.read(name))


def questions(content, prefix):
    if "jlpt_block" in content:
        result = []
        for q in content["jlpt_block"]["questions"]:
            options = q["choices"]
            answer = next(i for i, c in enumerate(options) if c["id"] == q["correctChoiceId"])
            result.append({"id":q["id"], "prompt":q["prompt"]["text"], "vi":q["prompt"].get("textVi"),
                           "choices":[c["text"] for c in options], "key":[answer], "why":q["explanation"]})
        return result
    result = []
    for i, q in enumerate(content["questions"]):
        item = {"id":f"{prefix}.{i+1}", "prompt":q["question_ja"], "vi":q.get("question"),
                "instruction":content.get("cluster_prompt_ja"), "why":q["explanation"]}
        if "blank_answers" in q:
            item["blanks"] = q["blank_answers"]
        else:
            item["choices"] = q["choices"]
            item["multi"] = "correct_indices" in q
            item["key"] = q.get("correct_indices", [q["correct_index"]])
        result.append(item)
    return result


def extra_section(section, audio_file=None):
    c = section["storage"]["content"]
    result = {"id":section["id"],"kind":section["kind"],"questions":questions(c,section["id"])}
    for item in c.get("jlpt_block",{}).get("mediaItems",[]):
        if item["kind"] == "audio":
            a = item["audio"]
            result.update(audio=audio_file, transcript=[a["scriptJaMd"],a["scriptViMd"]])
        elif item["kind"] == "passage":
            p = item["passage"]
            result["passage"] = [p["jaMd"],p["viMd"]]
    return result


def lesson(curriculum, roadmap, n, library, markdown):
    unit = load(curriculum, f"units/{n:02}.json")
    if unit["id"] != roadmap["unit_id"] or unit["lesson_number"] != n or roadmap["lesson_number"] != n:
        raise ValueError(f"Curriculum and roadmap disagree in lesson {n}")
    text = curriculum.read(unit["vocabulary"]["path"]).decode("utf-8-sig")
    words = [list(map(str.strip, line.strip().strip("|").split("|",4))) for line in text.splitlines()
             if re.match(r"^\|\s*\d+\s*\|",line)]
    if len(words) != unit["vocabulary"]["word_count"] or [int(w[0]) for w in words] != list(range(1,len(words)+1)):
        raise ValueError(f"Vocabulary rows differ in lesson {n}")
    data = {"n": n, "words": words, "nodes": roadmap["nodes"], "extra": {}}
    entries = {entry["id"]: entry for entry in unit["grammar_entries"]}
    exercises = {exercise["id"]: exercise for exercise in unit["exercises"]}
    for node in data["nodes"]:
        if node["kind"] == "grammar":
            entry = entries[node["entry_id"]]
            node["article_id"] = add_article(library, entry, markdown)
            node["title"] = library[node["article_id"]]["name"]
            node["patterns"] = [point["title"] for point in entry["source_points"]]
        elif node["kind"] == "grammar_practice":
            exercise = exercises[node["exercise_id"]]
            entry = entries[node["id"].removesuffix(".practice")]
            node["title"] = library[add_article(library, entry, markdown)]["name"]
            node["items"] = []
            for row in exercise["items"]:
                [item] = questions(row["storage"]["content"], row["id"])
                node["items"].append({**item, "id": row["id"]})
    supplement_paths = sorted({path for exercise in exercises.values() for path in exercise.get("files", [])})
    for path in supplement_paths:
        doc = load(curriculum, path)
        kind = Path(path).stem.replace("-", "_")
        if kind == "reading_exercises":
            data["extra"][kind] = {
                section["id"].split(".")[-1]: questions(section["storage"]["content"], section["id"])
                for section in doc
            }
        elif kind in ("assessment_exercises", "listening_exercises"):
            data["extra"][kind] = [extra_section(s, s.get("audio_file")) for s in doc["sections"]]
        else:
            data["extra"][kind] = doc.get("sections", doc.get("paragraphs"))
    source_skills = ROOT / f"normalized/lesson-{n:02}/skills.json"
    if source_skills.is_file():
        data["source_skills"] = json.loads(source_skills.read_bytes())
        present = {node["kind"] for node in data["nodes"]}
        skill_nodes = {node["kind"]: node for node in data["nodes"] if node["kind"] in SKILL_NODES}
        for kind, family in SKILL_NODES.items():
            if kind not in present and family in data["source_skills"]:
                skill_nodes[kind] = {"id": f"minna.l{n:02}.{kind}", "kind": kind,
                                     "optional": kind in {"listening", "short_reading", "long_reading"}}
        data["nodes"] = [node for node in data["nodes"] if node["kind"] not in SKILL_NODES]
        data["nodes"].extend(skill_nodes[kind] for kind in SKILL_NODES if kind in skill_nodes)
    present_skills = {node["kind"] for node in data["nodes"]}
    data["missing_skills"] = [
        kind for kind in SKILL_NODES if kind not in present_skills and kind != "renshuu_c"
    ]
    return data


def add_article(library, entry, markdown):
    new_entry = entry.get("new_entry")
    article_id = new_entry["key"] if new_entry else entry["pool_entry_id"]
    if article_id in library:
        return article_id
    folder = "minna-missing" if new_entry else "minna-mapped"
    fields, lines = parse(GRAMMAR / folder / entry["file"])
    expected = ("new" if new_entry else article_id, entry["pool_level"])
    if (fields["id"], fields["jlpt"]) != expected or (new_entry and fields["name"] != new_entry["name"]):
        raise ValueError(f"Grammar metadata differs for {entry['file']}")
    body = "\n".join(lines)
    # Preserve a link to remote illustrations without loading them on page open.
    body = re.sub(r'!\[([^\]]*)\]\((https?://[^ )]+)\)',
                  lambda m: f"[{m[1] or 'Xem ảnh minh họa'} (cần mạng)]({m[2]})", body)
    body = re.sub(r"(?m)^# [^\n]*\n", "", body, count=1)
    body = re.sub(r"<br\s*/?>", "  \n", body, flags=re.I)
    library[article_id] = {
        "id": article_id, "name": fields["name"], "level": fields["jlpt"],
        "meaning": fields.get("description", ""), "html": markdown(body), "new": bool(new_entry),
    }
    return article_id


def verify_package(archive, kind):
    manifest = load(archive, "manifest.json")
    if manifest["format"] != "minna-mapped-draft/v1" or manifest["kind"] != kind:
        raise ValueError(f"Unexpected Minna package: {archive.filename}")
    for name, digest in manifest["sha256"].items():
        if sha256(archive.read(name)).hexdigest() != digest:
            raise ValueError(f"Checksum mismatch for {name}")
    return manifest


def build(output=OUTPUT):
    markdown = mistune.create_markdown(escape=True,plugins=["table"])
    library, audio, lessons = {}, {}, []
    with ZipFile(RELEASE / "Minna-N5-N4-roadmap-draft.zip") as roadmap:
        revision = verify_package(roadmap, "roadmap")["revision"]
        for level, numbers in (("N5", range(1, 26)), ("N4", range(26, 51))):
            course = f"Minna-{level}"
            with ZipFile(RELEASE / f"{course}-curriculum-draft.zip") as curriculum:
                if verify_package(curriculum, "curriculum")["revision"] != revision:
                    raise ValueError(f"Curriculum and roadmap revisions differ for {course}")
                for n in numbers:
                    plan = load(roadmap, f"{course}/lessons/{n:02}.json")
                    lessons.append(lesson(curriculum, plan, n, library, markdown))
                for name in curriculum.namelist():
                    if name.endswith(".mp3"):
                        audio[name] = "data:audio/mpeg;base64," + base64.b64encode(curriculum.read(name)).decode()
    articles = sorted(library.values(), key=lambda article: (article["level"] != "N5", article["name"]))
    data = json.dumps({"lessons":lessons,"library":articles,"audio":audio},ensure_ascii=False,separators=(",",":"))
    data = data.replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count("__COURSE_JSON__") != 1:
        raise ValueError("Missing template data slot")
    html = template.replace("__COURSE_JSON__", data)
    with NamedTemporaryFile(dir=output.parent, suffix=".html.tmp", delete=False) as temporary:
        temporary.write(html.encode("utf-8"))
        draft = Path(temporary.name)
    try:
        draft.replace(output)
    finally:
        draft.unlink(missing_ok=True)
    question_count = sum(len(node.get("items", [])) for lesson in lessons for node in lesson["nodes"])
    print(f"{output} | {len(lessons)} lessons, {len(articles)} articles, {question_count} grammar questions")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    build(parser.parse_args().output)
