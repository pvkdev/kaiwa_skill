"""Collect the existing course material locally, preserving preview-relative media paths."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[4] / "kaiwa_skill/minna-n5-n4"
PREVIEW = ROOT / "exports/harumii/minna-50-exercises-preview.zip"
DEST = ROOT / "exports/giao-trinh"


def collect():
    files = {}
    with ZipFile(PREVIEW) as archive:
        manifest = json.loads(archive.read("manifest.json"))
        if manifest["format"] != "minna-curriculum-preview/v1" or manifest["lesson_count"] != 50:
            raise ValueError("Expected the Minna 50-lesson source preview")

        def read(name):
            data = archive.read(name)
            if hashlib.sha256(data).hexdigest() != manifest["sha256"][name]:
                raise ValueError(f"Checksum mismatch: {name}")
            return data

        for number in range(1, 51):
            nn = f"{number:02}"
            course = DEST / ("Minna-N5" if number <= 25 else "Minna-N4")
            lesson_path = f"lessons/{nn}.json"
            lesson = json.loads(read(lesson_path))
            grammar_path = f"normalized/lesson-{nn}/grammar.json"
            grammar = (ROOT / grammar_path).read_bytes()
            source = json.loads(grammar)
            if (lesson["lesson"] != number or source["lesson"] != number
                    or [g["grammar_ref"] for g in lesson["groups"]] != [p["id"] for p in source["points"]]):
                raise ValueError(f"Lesson or grammar references disagree: {nn}")
            files[course / grammar_path] = grammar
            lesson["nodes"] = [node for node in lesson["nodes"] if node["kind"] != "vocabulary_video"]
            files[course / lesson_path] = (json.dumps(lesson, ensure_ascii=False, indent=2) + "\n").encode()
            prefix = (f"supplements/{nn}/", f"samples/lesson-{nn}/")
            assets = [name for name in manifest["sha256"] if name.startswith(prefix)]
            assets.append(lesson["vocabulary"]["path"])
            for name in assets:
                target = (course / name).resolve()
                if not target.is_relative_to(course.resolve()):
                    raise ValueError(f"Invalid asset path: {name}")
                files[target] = read(name)

    # These are working copies. A repeated collection must preserve manual edits.
    for path, data in files.items():
        if path.exists() and path.read_bytes() != data:
            raise ValueError(f"Existing file differs; preserve it and reconcile the source: {path}")
    for path, data in files.items():
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as output:
                output.write(data)
    print(f"50 lessons, 50 VNJPClub grammar sources, {len(files)} files in {DEST}")


if __name__ == "__main__":
    collect()
