#!/usr/bin/env python3
"""Verify that Ch14 layout preserved sources, accepted art and lesson content."""
import hashlib
import json
from pathlib import Path

WORK = Path(__file__).resolve().parent
UNIT = WORK.parent.parent
ROOT = UNIT.parents[2]
CHAPTER = UNIT / "ch14-sir-richard"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def lesson(path):
    return json.loads(path.read_text().removeprefix("window.LESSON = ").rstrip().removesuffix(";"))


baseline = json.loads((WORK / "pre-layout-baseline.json").read_text())
sources = {}
for relative, expected in baseline["source_sha256"].items():
    actual = digest(ROOT / relative)
    assert actual == expected, f"Source changed: {relative}"
    sources[relative] = actual
accepted = json.loads((WORK / "accepted-image-hashes.json").read_text())
for name, expected in accepted.items():
    assert digest(CHAPTER / name) == expected, f"Accepted image changed: {name}"
original_batch = json.loads((WORK / "accepted-image-hashes-first-batch.json").read_text())
for name, expected in original_batch.items():
    if name not in ("07-autumn-thoughts.webp", "11-blocked-shot.webp"):
        assert digest(CHAPTER / name) == expected, f"Original accepted image changed: {name}"
retired = []
for number, slug in (("07", "07-autumn-thoughts"), ("11", "11-blocked-shot")):
    record = json.loads((WORK / f"retired-{number}-record.json").read_text())
    assert record["status"] == "archived", f"Original panel {number} archive is not complete"
    assert digest(Path(record["archive_path"])) == original_batch[slug + ".png"]
    retired.append(record)
before_p7 = json.loads((WORK / "accepted-image-hashes-before-p7-fix.json").read_text())
for name, expected in before_p7.items():
    if name != "07-autumn-thoughts.webp":
        assert digest(CHAPTER / name) == expected, f"Image changed during P7 redo: {name}"
before = lesson(WORK / "pre-layout-data.js")
after = lesson(CHAPTER / "data.js")
changes = []
for old_panel, new_panel in zip(before["panels"], after["panels"], strict=True):
    for index, (old, new) in enumerate(zip(old_panel.get("bubbles", []), new_panel.get("bubbles", []), strict=True)):
        for field in baseline["allowed_layout_fields"]:
            if old.get(field) != new.get(field):
                changes.append({"panel": new_panel["n"], "bubble": index, "field": field,
                                "before": old.get(field), "after": new.get(field)})
for data in (before, after):
    for panel in data["panels"]:
        for bubble in panel.get("bubbles", []):
            for field in baseline["allowed_layout_fields"]:
                bubble.pop(field, None)
assert before == after, "Lesson content changed beyond allowed bubble placement fields"
report = {"result": "PASS", "sources": sources, "accepted_image_count": len(accepted),
          "accepted_image_hashes": accepted, "semantic_content_unchanged": True,
          "original_35_images_unchanged": True, "other_39_images_unchanged_during_p7_redo": True,
          "retired_originals": retired,
          "bubble_placement_changes": changes, "data_sha256": digest(CHAPTER / "data.js")}
(WORK / "preservation-check.json").write_text(json.dumps(report, indent=2) + "\n")
print(f"PRESERVATION PASS: {len(sources)} sources, {len(accepted)} accepted PNGs, "
      f"unchanged lesson content, {len(changes)} permitted placement-field changes.")
