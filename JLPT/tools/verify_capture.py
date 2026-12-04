"""Compare a candidate package back to the immutable SingleFile question sheets."""
import argparse
import base64
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

from convert_singlefile import ROOT, SingleFileDocument, first, ja, passage_markdown, question_images, tidy
from audit_sources import ANSWER, appendix_answers, source_explanation
from validate_package import source_snapshot


def verify(package, root):
    nodes = {n["nodeId"]: n for n in package["annotations"]["nodes"]}
    source_answers = {a["questionId"]: a for a in package["annotations"]["answers"]}
    fields = {}
    for field in package["annotations"]["fields"]:
        if field["fieldPointer"] == "/explanation":
            fields.setdefault(field["targetId"], []).append(field)
    counts = Counter()
    reviewed = json.loads((ROOT / "tools/reviewed-image-corrections.json").read_bytes()).get(package["packageId"], {})
    text_proofs = json.loads((ROOT / "tools/reviewed-text-corrections.json").read_bytes()).get(package["packageId"], {})
    form_options = json.loads((ROOT / "tools/reviewed-form-options.json").read_bytes()).get(package["packageId"], {})
    used_form_options = set()
    instruction_proofs = json.loads((ROOT / "tools/reviewed-mondai-instructions.json").read_bytes()).get(package["packageId"], {})
    used_instruction_proofs = set()
    passage_groups = json.loads((ROOT / "tools/reviewed-passage-groups.json").read_bytes()).get(package["packageId"], {})
    source_by_id = {s["sourceId"]: s for s in package["sources"]}

    def same(expected, actual, field):
        if expected != actual:
            raise ValueError(f"{source['localPath']} {field}: package differs from source")

    def checked_text(original, actual, question_id, field):
        proof = text_proofs.get(question_id, {}).get(field)
        enforce_after = bool(proof and proof.get("enforceAfter")
                             and package["revision"] >= proof.get("minRevision", 0))
        if original == actual and not enforce_after:
            return
        if proof is None:
            same(original, actual, locator + "/" + field)
            return
        supplement = source_by_id.get(proof["supplementSourceId"])
        same((part, locator, source["sha256"]), (proof["section"], proof["locator"], proof["captureSha256"]),
             locator + "/reviewed text identity")
        same(True, bool(supplement) and supplement["sha256"] == proof["supplementSha256"]
             and sha256(source_snapshot(root, supplement).read_bytes()).hexdigest() == proof["supplementSha256"],
             locator + "/reviewed text supplement")
        for value, key in ((original, "beforeSha256"), (actual, "afterSha256")):
            same(sha256(value.encode("utf-8")).hexdigest(), proof[key], locator + "/" + field)
        counts["reviewedTextCorrections"] += 1

    for source in package["sources"]:
        part = source["sourceId"]
        if part not in ("listening", "written"):
            continue
        raw = source_snapshot(root, source).read_bytes()
        same(source["sha256"], sha256(raw).hexdigest(), "SHA-256")
        document = SingleFileDocument()
        document.feed(raw.decode("utf-8-sig"))
        document.close()
        source_mondais = document.root.find("mondai-block")
        package_mondais = {m["id"]: m for tab in package["content"].values() for m in tab["mondais"]}
        for mondai_id, proof in instruction_proofs.items():
            if proof["sourceId"] != part:
                continue
            if package["revision"] < proof.get("minRevision", 0):
                used_instruction_proofs.add(mondai_id)
                continue
            node = nodes[mondai_id]
            mondai = package_mondais[mondai_id]
            ordinal = int(proof["locator"].removeprefix("(.mondai-block)[").removesuffix("]"))
            same((part, proof["locator"], source["sha256"]),
                 (node["sourceId"], node["locator"], proof["captureSha256"]),
                 proof["locator"] + "/reviewed instruction identity")
            same(proof["before"], tidy(ja(first(source_mondais[ordinal - 1], "tieude"))),
                 proof["locator"] + "/captured instruction")
            supplement = source_by_id.get(proof["supplementSourceId"])
            same(True, bool(supplement) and supplement["sha256"] == proof["supplementSha256"]
                 and sha256(source_snapshot(root, supplement).read_bytes()).hexdigest() == proof["supplementSha256"],
                 proof["locator"] + "/printed instruction supplement")
            same(proof["after"], mondai["instruction"], proof["locator"] + "/printed instruction")
            same(True, any(f["targetId"] == mondai_id and f["fieldPointer"] == "/instruction"
                           and f["sourceId"] == proof["supplementSourceId"] and f["reviewStatus"] == "approved"
                           for f in package["annotations"]["fields"]), proof["locator"] + "/instruction provenance")
            used_instruction_proofs.add(mondai_id)
            counts["reviewedMondaiInstructions"] += 1
        compiled = [(q, b) for section, tab in package["content"].items()
                    if (section == "choukai") == (part == "listening")
                    for m in tab["mondais"] for b in m["blocks"] for q in b["questions"]]
        originals = document.root.find("q-item")
        printed = passage_groups.get("printedQuestion")
        if printed and part == passage_groups["section"] and len(compiled) == len(originals) + 1:
            same(passage_groups["captureSha256"], source["sha256"], "supplemented capture")
            same(printed["acceptedOrder"], [q["id"] for q, _ in compiled], "supplemented question order")
            by_id = {q["id"]: (q, b) for q, b in compiled}
            qid = printed["id"]
            added, block = by_id[qid]
            for sid, fingerprint in printed["supplementSources"].items():
                supplement = source_by_id[sid]
                same((fingerprint, fingerprint), (supplement["sha256"], sha256(source_snapshot(root, supplement).read_bytes()).hexdigest()), sid)
            same((printed["blockId"], printed["sourceId"], printed["locator"]),
                 (block["id"], nodes[qid]["sourceId"], nodes[qid]["locator"]), "printed question identity")
            same(printed["choices"], [[c["id"], c["text"]] for c in added["choices"]], "printed choices")
            same((printed["prompt"], printed["imageUrl"]), (added["prompt"]["text"], added.get("imageUrl")), "printed prompt")
            answer = source_answers[qid]
            key = printed["correctChoiceId"]
            same((key, key, key, printed["sourceId"], "source_confirmed"),
                 (added["correctChoiceId"], answer["sourceChoiceId"], answer["resolvedChoiceId"], answer["sourceId"], answer["resolution"]), "printed answer")
            same(printed["scriptSha256"], sha256(added["jlptListenScript"]["scriptJaMd"].encode()).hexdigest(), "printed script")
            same(printed["explanationSha256"], sha256(added["explanation"].encode()).hexdigest(), "printed explanation")
            compiled = [by_id[uid] for uid in printed["captureOrder"]]
            counts["printedSupplementQuestions"] += 1
        same(len(originals), len(compiled), "question count")
        appendix = appendix_answers(document.root)
        materials = {}
        previous = []
        for element in document.root.find("mondai-block"):
            group = element.find("q-item")
            if group:
                texts = [passage_markdown(p) for p in element.find("passage-content")]
                texts.extend(passage_markdown(p) for p in element.find("vnjp-dokkai-thongtindich")
                             if p in element.children)
                for q in group:
                    materials[q.attrs["id"]] = [p for p in texts if p]
                previous = [q.attrs["id"] for q in group]
            else:
                extra = first(element, "vnjp-dokkai-thongtindich")
                if extra and not extra.text().strip():
                    japanese = first(element, "vnjp-dokkai-thongtin")
                    if japanese and japanese.text().strip():
                        extra = japanese
                if extra:
                    for anchor in previous:
                        materials[anchor].append(passage_markdown(extra))
        for original, (question, block) in zip(originals, compiled, strict=True):
            locator = "#" + original.attrs["id"]
            identity = nodes[question["id"]]
            same((part, locator, first(original, "q-no").text()),
                 (identity["sourceId"], identity["locator"], identity["sourceNumber"]), locator + "/order")
            checked_text(tidy(ja(first(original, "vnjp-quiz-q"))), question["prompt"]["text"], question["id"], "prompt")
            materials_here = materials[original.attrs["id"]]
            passages = [item["passage"]["jaMd"] for item in block["mediaItems"] if item["kind"] == "passage"]
            regroup = passage_groups.get("questions", {}).get(question["id"])
            if regroup and materials_here != passages:
                same((part, locator, source["sha256"]),
                     (passage_groups["section"], regroup["locator"], passage_groups["captureSha256"]),
                     locator + "/reviewed passage grouping identity")
                hashes = lambda values: [sha256(v.encode("utf-8")).hexdigest() for v in values]
                same(regroup["original"], hashes(materials_here), locator + "/original passage grouping")
                same(regroup["reviewed"], hashes(passages), locator + "/reviewed passage grouping")
                same(regroup["mediaIds"], [i["id"] for i in block["mediaItems"] if i["kind"] == "passage"],
                     locator + "/reviewed passage media")
                counts["reviewedPassageGroups"] += 1
            else:
                same(len(materials_here), len(passages), locator + "/passage count")
                for i, (expected, actual_text) in enumerate(zip(materials_here, passages, strict=True)):
                    checked_text(expected, actual_text, question["id"], f"passage/{i}")
            choices = original.find("choice")
            form_proof = form_options.get(question["id"])
            if form_proof:
                same((part, locator, first(original, "q-no").text(), source["sha256"]),
                     (form_proof["section"], form_proof["locator"], form_proof["sourceNumber"],
                      form_proof["captureSha256"]), locator + "/reviewed form identity")
                supplement = source_by_id.get(form_proof["supplementSourceId"])
                same(True, bool(supplement) and supplement["sha256"] == form_proof["supplementSha256"]
                     and sha256(source_snapshot(root, supplement).read_bytes()).hexdigest() == form_proof["supplementSha256"],
                     locator + "/reviewed form supplement")
                same(form_proof["rawChoices"],
                     [[chr(97 + i), tidy(ja(first(element, "choice-text")))] for i, element in enumerate(choices)],
                     locator + "/reviewed raw choices")
                same(form_proof["reviewedChoices"],
                     [[choice["id"], choice["text"]] for choice in question["choices"]],
                     locator + "/reviewed choices")
                same(True, f"４．{form_proof['scriptOption4']}" in question["jlptListenScript"]["scriptJaMd"],
                     locator + "/spoken fourth option")
                same(form_proof["reviewedChoices"],
                     [[label["choiceId"], label["label"]] for label in identity["sourceChoiceLabels"]],
                     locator + "/reviewed choice labels")
                answer_proof = source_answers[question["id"]]
                same((form_proof["key"],) * 3 + (part, "source_confirmed"),
                     (question["correctChoiceId"], answer_proof["sourceChoiceId"],
                      answer_proof["resolvedChoiceId"], answer_proof["sourceId"], answer_proof["resolution"]),
                     locator + "/reviewed answer")
                used_form_options.add(question["id"])
                counts["reviewedFormOptions"] += 1
            else:
                same(len(choices), len(question["choices"]), locator + "/choice count")
                for i, (element, choice) in enumerate(zip(choices, question["choices"], strict=True)):
                    checked_text(tidy(ja(first(element, "choice-text"))), choice["text"], question["id"], f"choice/{i}")
            explanation, _ = source_explanation(original, appendix)
            origins = fields.get(question["id"], [])
            if explanation:
                same(explanation, question["explanation"], locator + "/explanation")
                same([("source", part)], [(f["origin"], f["sourceId"]) for f in origins], locator + "/explanation/origin")
                counts["sourceExplanations"] += 1
            elif question["explanation"]:
                same(True, len(origins) == 1 and origins[0]["origin"] in {"ai", "human"}, locator + "/explanation/origin")
                counts["authoredExplanations"] += 1
            answer = source_answers[question["id"]]
            foreign_key = text_proofs.get(question["id"], {}).get("supplementAnswer")
            if foreign_key and answer["sourceId"] == foreign_key["sourceId"] and answer["resolution"] == "source_confirmed":
                evidence = source_by_id[foreign_key["sourceId"]]
                same((source["sha256"], locator, evidence["sha256"], sha256(source_snapshot(root, evidence).read_bytes()).hexdigest()),
                     (foreign_key["captureSha256"], foreign_key["locator"], foreign_key["sha256"], foreign_key["sha256"]), locator + "/supplemental answer source")
                marked = [chr(97 + i) for i, choice in enumerate(choices) if "choice-correct" in choice.classes]
                graded = [int(m[1]) for line in original.find("result-line") for m in ANSWER.finditer(line.text())]
                variant = foreign_key.get("capturedVariantKey")
                if variant:
                    same(([variant], [ord(variant) - 96]), (marked, graded), locator + "/original variant key")
                    master = source_by_id["master"]
                    same(master["sha256"], foreign_key["masterSha256"], locator + "/audio variant master")
                    same(True, variant != foreign_key["key"], locator + "/different recorded form")
                    cited = source_by_id[foreign_key["keyWitnessId"]]
                    same((cited["sha256"], sha256(source_snapshot(root, cited).read_bytes()).hexdigest()),
                         (foreign_key["keyWitnessSha256"],) * 2, locator + "/recorded form answer witness")
                else:
                    same(([], []), (marked, graded), locator + "/missing original key")
                same([foreign_key["key"]] * 3, [answer["sourceChoiceId"], answer["resolvedChoiceId"], question["correctChoiceId"]], locator + "/supplemental key")
                counts["supplementalKeys"] += 1
            elif form_proof:
                same([form_proof["rawMarkedKey"]] if form_proof["rawMarkedKey"] else [],
                     [chr(97 + i) for i, c in enumerate(choices) if "choice-correct" in c.classes],
                     locator + "/reviewed raw marked key")
                same([ord(form_proof["key"]) - 96],
                     [int(match[1]) for line in original.find("result-line") for match in ANSWER.finditer(line.text())],
                     locator + "/reviewed graded key")
            elif answer["resolution"] == "source_confirmed":
                same([chr(97 + i) for i, c in enumerate(choices) if "choice-correct" in c.classes],
                     [question["correctChoiceId"]], locator + "/key")
                same([int(match[1]) for line in original.find("result-line") for match in ANSWER.finditer(line.text())],
                     [ord(question["correctChoiceId"]) - 96], locator + "/gradedKey")
            images = question_images(original)
            hashes = ["asset://" + sha256(base64.b64decode(n.attrs["src"].split(",", 1)[1], validate=True)).hexdigest()
                      for n in images]
            actual_url = question.get("imageUrl")
            actual = [actual_url] if actual_url else []
            correction = reviewed.get(question["id"])
            if isinstance(correction, list):
                correction = next((proof for proof in correction if proof["replacement"] == actual_url), None)
            if correction and actual != hashes:
                proof = source_by_id.get(correction["supplementSourceId"])
                same((part, source["sha256"], locator), (correction["section"], correction["captureSha256"],
                     correction["locator"]), locator + "/image identity")
                same(hashes, [correction["original"]] if correction["original"] else [], locator + "/original image")
                same(actual_url, correction["replacement"], locator + "/reviewed image")
                same(True, proof is not None and proof["sha256"] == correction["supplementSha256"] and
                     sha256(source_snapshot(root, proof).read_bytes()).hexdigest() == proof["sha256"],
                     locator + "/supplement")
                counts["reviewedImageCorrections"] += 1
            else:
                same(hashes, actual, locator + "/image")
            script = tidy(ja(first(original, "vnjp-choukai-script-inner")))
            if script:
                candidates = [(question.get("jlptListenScript") or {}).get("scriptJaMd")]
                candidates += [i["audio"]["scriptJaMd"] for i in block["mediaItems"] if i["kind"] == "audio"]
                script_group = passage_groups.get("scriptGroups", {}).get(question["id"])
                master_group = text_proofs.get(question["id"], {}).get("sharedMasterScript")
                if master_group and package["revision"] >= master_group["minRevision"]:
                    media = [m for m in block["mediaItems"] if m.get("id") == master_group["mediaId"]]
                    same([q["id"] for q in block["questions"]], master_group["questionIds"], locator + "/shared prompts")
                    same(1, len(media), locator + "/shared recording")
                    checked_text(script, media[0]["audio"]["scriptJaMd"], question["id"], "sharedMasterScript")
                elif script_group and script not in candidates:
                    same((part, source["sha256"], locator), (passage_groups["section"], passage_groups["captureSha256"],
                         script_group["locator"]), locator + "/script group identity")
                    same(script_group["original"], sha256(script.encode()).hexdigest(), locator + "/original script group")
                    same(script_group["reviewed"], sha256((candidates[0] or "").encode()).hexdigest(), locator + "/reviewed script group")
                    counts["reviewedScriptGroups"] += 1
                elif script not in candidates or (
                        text_proofs.get(question["id"], {}).get("script", {}).get("supplementSourceId") in source_by_id):
                    augmented = candidates[0]
                    script_proof = text_proofs.get(question["id"], {}).get("script", {})
                    insertion = script_proof.get("spokenInsertion")
                    substitutions = script_proof.get("spokenReplacements")
                    if insertion:
                        at = insertion["at"]
                        same(script[:at] + insertion["text"] + script[at:], augmented,
                             locator + "/documented spoken insertion")
                    elif substitutions:
                        restored = script
                        for old, new in substitutions:
                            same(1, restored.count(old), locator + "/unique source span")
                            restored = restored.replace(old, new, 1)
                        same(restored, augmented, locator + "/documented spoken replacements")
                    else:
                        same(True, isinstance(augmented, str) and ("\n" + script + "\n") in ("\n" + augmented + "\n"),
                             locator + "/unaltered source script")
                    checked_text(script, augmented, question["id"], "script")
                counts["sourceScripts"] += 1
            counts[part] += 1
            counts["choiceTexts"] += len(choices)
            counts["questionImages"] += len(images)
    same(set(form_options), used_form_options, "reviewed form proof coverage")
    same(set(instruction_proofs), used_instruction_proofs, "reviewed instruction proof coverage")
    return dict(counts)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("package", type=Path)
    cli.add_argument("--root", type=Path, default=ROOT)
    args = cli.parse_args()
    try:
        print(json.dumps(verify(json.loads(args.package.read_bytes()), args.root.resolve()), indent=2))
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(str(exc))
