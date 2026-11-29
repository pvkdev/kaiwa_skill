"""Assemble local Minna curriculum and roadmap drafts from reviewed pool bindings."""
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from curriculum_templates import convert, storage_content
from grammar_upload import baseline


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "exports/giao-trinh"
DEST = ROOT / "exports/minna-batch"
BINDINGS = ROOT / "authored/minna-mapped/bindings.json"
MEDIA_BY_NODE = {
    "shadowing": ("shadowing",),
    "listening": ("listening_exercises",),
    "short_reading": ("short_reading", "reading_exercises"),
    "long_reading": ("long_reading", "reading_exercises"),
    "renshuu_c": ("conversation",),
    "kaiwa": ("conversation",),
    "assessment": ("assessment_exercises",),
    "conversation_video": (),
}


def load(path):
    return json.loads(path.read_bytes())


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def binding_index(rows, pool):
    index = {}
    for row in rows:
        key = row["lesson"], row["ref"]
        if key in index or not row["evidence"].strip():
            raise ValueError(f"Repeated or undocumented binding: {key}")
        ids = [row["pool_id"], *row.get("supporting_pool_ids", [])]
        if ids != [None] and (len(ids) != len(set(ids)) or any(uid not in pool for uid in ids)):
            raise ValueError(f"Invalid pool UUIDs: {key} {ids}")
        index[key] = row
    return index


def practice(lesson, pilot_dir):
    entries = [item for group in lesson["groups"] for item in group["practice"]]
    if lesson["lesson"] != 39:
        return entries
    # The pilot adds six questions and fixes the order within the て／で node.
    known = {item["id"]: item for item in entries}
    pilot_mapping = load(pilot_dir / "mapping.json")
    authored = load(pilot_dir / "bai-tap.json")
    ordered_ids = [
        item_id for node in pilot_mapping["nodes"] for item_id in node.get("exercise_ids", [])
    ]
    if set(ordered_ids) != set(authored) or not set(known) <= set(authored):
        raise ValueError("Bài 39: pilot exercise references disagree with preview")
    result = []
    for item_id in ordered_ids:
        if item_id in known:
            result.append(known[item_id])
            continue
        item = authored[item_id]
        section = {
            "id": item_id + ".section", "kind": "manualQnA",
            "cluster_prompt_ja": item["instruction_vi"], "questions": [item],
        }
        [(_, payload)] = convert({"sections": [section]})
        result.append({**item, "storage": storage_content(payload)})
    return result


def project(lesson, rows, pool, pilot_dir):
    number = lesson["lesson"]
    key = f"minna.l{number:02}"
    source = {item["grammar_ref"]: item for item in lesson["groups"]}
    stable_ids = {
        node["grammar_ref"]: node["id"].removesuffix(".video")
        for node in lesson["nodes"] if node["kind"] == "grammar_video"
    }
    entries = {}
    targets = {}
    unresolved = []
    for ref, point in source.items():
        row = rows.pop((number, ref))
        ids = [row["pool_id"], *row.get("supporting_pool_ids", [])]
        if ids == [None]:
            unresolved.append({"ref": ref, "title": point["title"], "reason": row["evidence"]})
        targets[ref] = []
        for part, uid in enumerate(ids, 1):
            identity = uid or ref
            if identity not in entries:
                filename, pool_level, title = pool[uid] if uid else (None, None, point["title"])
                suffix = f".part{part:02}" if part > 1 else ""
                entries[identity] = {
                    "id": stable_ids[ref] + suffix, "pool_entry_id": uid, "pool_level": pool_level,
                    "title": title, "file": f"{pool_level}/{filename}" if filename else None,
                    "source_points": [],
                }
            entries[identity]["source_points"].append({
                "ref": ref, "title": point["title"], "evidence": row["evidence"],
            })
            targets[ref].append(identity)

    position = {identity: i for i, identity in enumerate(entries)}
    unresolved_refs = {point["ref"] for point in unresolved}
    item_ids = set()
    by_entry = defaultdict(list)
    for item in practice(lesson, pilot_dir):
        if item["id"] in item_ids or not item["grammar_refs"]:
            raise ValueError(f"Invalid exercise ID or grammar references: {item['id']}")
        item_ids.add(item["id"])
        needed = (identity for ref in item["grammar_refs"] for identity in targets[ref])
        target = max(needed, key=position.__getitem__)
        by_entry[target].append(item)

    vocabulary = [node for node in lesson["nodes"] if node["kind"] == "vocabulary_learning"]
    if len(vocabulary) != 1 or any(node["kind"] == "vocabulary_video" for node in lesson["nodes"]):
        raise ValueError(f"Unexpected vocabulary nodes: {key}")
    nodes = [{**vocabulary[0], "content_ref": lesson["vocabulary"]["path"]}]
    exercises = []
    for identity, entry in entries.items():
        mapped = entry["pool_entry_id"] is not None
        nodes.append({"id": entry["id"], "kind": "grammar" if mapped else "pending_grammar",
                      "entry_id": entry["id"], "status": "mapped" if mapped else "pending_pool_binding"})
        if by_entry[identity]:
            exercise_id = f"{entry['id']}.practice"
            pending = any(unresolved_refs.intersection(item["grammar_refs"]) for item in by_entry[identity])
            nodes.append({"id": exercise_id, "kind": "grammar_practice", "exercise_id": exercise_id,
                          "status": "pending_pool_binding" if pending else "authored_preview"})
            exercises.append({"id": exercise_id, "kind": "grammar_practice", "items": by_entry[identity]})

    supplements = lesson.get("supplements", {})
    for node in lesson["nodes"]:
        kind = node["kind"]
        if kind not in MEDIA_BY_NODE:
            continue
        required = MEDIA_BY_NODE[kind]
        paths = [supplements[name] for name in required if name in supplements]
        pending = len(paths) != len(required) or not required
        nodes.append({**node, "exercise_id": None if pending else node["id"],
                      "status": "pending_source" if pending and required else node["status"]})
        if not pending:
            exercises.append({"id": node["id"], "kind": kind, "files": paths})

    unit = {
        "id": key, "lesson_number": number, "label": f"Bài {number:02}",
        "vocabulary": lesson["vocabulary"], "grammar_entries": list(entries.values()),
        "grammar_source": lesson["grammar_source"], "source_snapshot": lesson["source_snapshot"],
        "exercises": exercises, "unresolved_grammar": unresolved,
    }
    roadmap = {"unit_id": key, "lesson_number": number,
               "nodes": [{"order": i, **node} for i, node in enumerate(nodes, 1)]}
    return unit, roadmap


def package(path, files, kind, courses):
    manifest = {
        "format": "minna-mapped-draft/v1", "kind": kind, "revision": 1,
        "status": "draft", "courses": courses,
        "sha256": {name: hashlib.sha256(data).hexdigest() for name, data in files.items()},
    }
    with ZipFile(path, "x", ZIP_DEFLATED) as archive:
        for name, data in [*files.items(), ("manifest.json", encode(manifest))]:
            archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
    with ZipFile(path) as archive:
        if archive.testzip() or any(archive.read(name) != data for name, data in files.items()):
            raise ValueError(f"ZIP integrity check failed: {path}")


def build(pilot_dir, output):
    pool = baseline()
    rows = binding_index(load(BINDINGS), pool)
    course_packages = {}
    route_files = {}
    report = {}
    for level, numbers in (("N5", range(1, 26)), ("N4", range(26, 51))):
        course = f"Minna-{level}"
        local = SOURCE / course
        files = {}
        for number in numbers:
            source = load(local / "lessons" / f"{number:02}.json")
            unit, roadmap = project(source, rows, pool, pilot_dir)
            files[f"units/{number:02}.json"] = encode(unit)
            route_files[f"{course}/lessons/{number:02}.json"] = encode(roadmap)
            names = {unit["vocabulary"]["path"]}
            for exercise in unit["exercises"]:
                names.update(exercise.get("files", []))
            for audio in (local / "supplements" / f"{number:02}").rglob("*.mp3"):
                names.add(audio.relative_to(local).as_posix())
            files.update({name: (local / name).read_bytes() for name in sorted(names)})
            report[str(number)] = {
                "mapped_entries": sum(entry["pool_entry_id"] is not None for entry in unit["grammar_entries"]),
                "unresolved_grammar": unit["unresolved_grammar"],
                "grammar_questions": sum(len(exercise.get("items", [])) for exercise in unit["exercises"]),
                "pending_nodes": [node["kind"] for node in roadmap["nodes"]
                                  if node.get("status") in {"pending_source", "planned"}],
            }
        course_packages[course] = files
    if rows:
        raise ValueError(f"Bindings outside the 50-lesson catalog: {sorted(rows)}")
    output.mkdir(parents=True, exist_ok=True)
    for course, files in course_packages.items():
        package(output / f"{course}-curriculum-draft.zip", files, "curriculum", [course])
    package(output / "Minna-N5-N4-roadmap-draft.zip", route_files, "roadmap", list(course_packages))
    (output / "coverage.json").write_bytes(encode(report))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pilot_dir", type=Path)
    parser.add_argument("--output", type=Path, default=DEST)
    args = parser.parse_args()
    build(args.pilot_dir, args.output)
