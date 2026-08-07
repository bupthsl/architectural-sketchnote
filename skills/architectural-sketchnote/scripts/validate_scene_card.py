#!/usr/bin/env python3
"""Validate an Architectural Sketchnote Scene Analysis Card JSON file."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

REQUIRED = {
    "source": ("image", "output", "language"),
    "facts": ("building", "date_time", "weather"),
    "camera": ("viewpoint", "horizon", "verticals", "vanishing", "crop_occlusion"),
    "geometry": (
        "silhouette",
        "major_masses",
        "floors",
        "bays_grid",
        "openings",
        "roofline",
        "identity_features",
        "material_boundaries",
        "must_keep",
        "ambiguity",
    ),
    "light_color": (
        "light_direction",
        "value_structure",
        "cool_blue",
        "warm_yellow",
        "pink_purple",
    ),
    "sheet": ("subject_envelope", "protected_zones", "insets", "notes", "signature"),
}

LIST_FIELDS = {
    ("geometry", "identity_features"),
    ("geometry", "material_boundaries"),
    ("geometry", "must_keep"),
    ("sheet", "protected_zones"),
    ("sheet", "insets"),
    ("sheet", "notes"),
}

RENDERABLE_LOCATION = {
    "user-provided",
    "metadata-confirmed",
    "visually-confirmed",
    "high",
}
LOCATION_CONFIDENCE = RENDERABLE_LOCATION | {"medium", "low", "unconfirmed"}
LOCATION_GRANULARITY = {
    "building",
    "landmark",
    "street",
    "district",
    "city",
    "region",
    "country",
    "omit",
}
SIGNATURE_MODES = {"custom-text", "custom-reference", "omit"}
OMIT_VALUES = {"", "OMIT", "NONE", "UNCONFIRMED", "UNKNOWN"}


def load_card(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"file not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}"
        ) from exc
    if not isinstance(value, dict):
        raise ValueError("card root must be a JSON object")
    return value


def validate_card(card: dict[str, Any]) -> list[str]:
    errors: list[str] = []

    for section, fields in REQUIRED.items():
        value = card.get(section)
        if not isinstance(value, dict):
            errors.append(f"{section}: required object is missing")
            continue
        for field in fields:
            item = value.get(field)
            if item is None or item == "":
                errors.append(f"{section}.{field}: required value is missing")
            elif (section, field) in LIST_FIELDS and not isinstance(item, list):
                errors.append(f"{section}.{field}: must be a list")

    output = str(card.get("source", {}).get("output", "")).lower().replace(" ", "")
    if "9:16" not in output and "9x16" not in output:
        errors.append("source.output: default output must contain 9:16")

    loc = card.get("location")
    if not isinstance(loc, dict):
        errors.append("location: required object is missing")
    else:
        confidence = loc.get("confidence")
        label = str(loc.get("selected_label", "")).strip()
        label_is_omit = label.upper() in OMIT_VALUES

        if confidence not in LOCATION_CONFIDENCE:
            errors.append("location.confidence: unsupported value")
        if loc.get("granularity") not in LOCATION_GRANULARITY:
            errors.append("location.granularity: unsupported value")
        for key in ("evidence", "candidates", "conflicts"):
            if not isinstance(loc.get(key), list):
                errors.append(f"location.{key}: must be a list")
        if confidence in RENDERABLE_LOCATION and label_is_omit:
            errors.append("location.selected_label: renderable confidence requires a label")
        if confidence not in RENDERABLE_LOCATION and not label_is_omit:
            errors.append("location.selected_label: non-renderable confidence must use OMIT")
        if (
            confidence in {"visually-confirmed", "high"}
            and isinstance(loc.get("evidence"), list)
            and len(loc["evidence"]) < 2
        ):
            errors.append(
                "location.evidence: visually-confirmed/high requires at least two items"
            )
        if isinstance(loc.get("candidates"), list) and len(loc["candidates"]) > 5:
            errors.append("location.candidates: keep at most five")

    signature = card.get("sheet", {}).get("signature")
    if not isinstance(signature, dict):
        errors.append("sheet.signature: must be an object")
    else:
        mode = signature.get("mode")
        text = str(signature.get("text", "")).strip()
        reference = str(signature.get("reference_image", "")).strip()
        count = signature.get("count")
        size = signature.get("size_percent")

        if mode not in SIGNATURE_MODES:
            errors.append("sheet.signature.mode: unsupported mode")
        if mode == "custom-text" and (not text or text.upper() in OMIT_VALUES):
            errors.append("sheet.signature.text: custom-text requires verbatim text")
        if mode == "custom-reference" and reference.upper() in OMIT_VALUES:
            errors.append(
                "sheet.signature.reference_image: custom-reference requires an image"
            )
        if mode == "omit" and count != 0:
            errors.append("sheet.signature.count: omit requires 0")
        if mode in {"custom-text", "custom-reference"} and count != 1:
            errors.append("sheet.signature.count: active signature requires 1")
        if mode == "custom-text" and not 1 <= len(text) <= 32:
            errors.append("sheet.signature.text: use 1–32 visible characters")
        if any(ord(char) < 32 for char in text):
            errors.append("sheet.signature.text: control characters/newlines forbidden")
        if not isinstance(size, (int, float)) or not 2 <= size <= 12:
            errors.append("sheet.signature.size_percent: use 2–12")

    insets = card.get("sheet", {}).get("insets")
    notes = card.get("sheet", {}).get("notes")
    must_keep = card.get("geometry", {}).get("must_keep")

    if isinstance(insets, list) and not 2 <= len(insets) <= 4:
        errors.append("sheet.insets: provide 2–4")
    if isinstance(notes, list):
        if not 1 <= len(notes) <= 10:
            errors.append("sheet.notes: provide 1–10; target 6–10")
        for index, note in enumerate(notes):
            if len(str(note).split()) > 5:
                errors.append(f"sheet.notes[{index}]: keep to 1–5 words")
    if isinstance(must_keep, list) and len(must_keep) < 3:
        errors.append("geometry.must_keep: record at least three facts")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("card", type=Path)
    args = parser.parse_args()

    try:
        card = load_card(args.card)
    except ValueError as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        return 1

    errors = validate_card(card)
    if errors:
        print("INVALID")
        for error in errors:
            print(f"- {error}")
        return 1

    print("VALID: Scene Analysis Card satisfies the schema.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
