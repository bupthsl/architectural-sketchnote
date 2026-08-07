#!/usr/bin/env python3
"""Compile a source-locked prompt from a validated Scene Analysis Card."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from validate_scene_card import (
    OMIT_VALUES,
    RENDERABLE_LOCATION,
    load_card,
    validate_card,
)


def joined(value: Any) -> str:
    if isinstance(value, list):
        return "; ".join(str(item) for item in value)
    return str(value)


def target(value: Any) -> str:
    text = str(value).strip()
    if text.upper() in OMIT_VALUES:
        return "none—omit this accent"
    return text


def fact_rule(label: str, value: Any) -> str:
    text = str(value).strip()
    if text.upper() in OMIT_VALUES:
        return f"Omit the {label}."
    if text.lower().startswith("observed "):
        observation = text[9:].strip()
        return (
            f'Use only the generic observed {label} “{observation}”; '
            "do not imply an exact record."
        )
    return f'Write the {label} exactly as “{text}”.'


def location_rule(card: dict[str, Any]) -> str:
    loc = card["location"]
    label = str(loc.get("selected_label", "OMIT")).strip()
    if (
        loc.get("mode") == "omit"
        or loc.get("confidence") not in RENDERABLE_LOCATION
        or label.upper() in OMIT_VALUES
    ):
        return "Omit every location or place label; print no candidate."
    return (
        f'Write the evidence-backed public place label exactly as “{label}”; '
        "render no other candidate."
    )


def signature_rule(card: dict[str, Any]) -> str:
    signature = card["sheet"]["signature"]
    mode = signature["mode"]

    if mode == "omit":
        return (
            "Render no signature, watermark, logo, initials, or signature-like mark "
            "anywhere."
        )

    placement = signature["placement"]
    style = signature["style"]
    color = signature["color"]
    size = signature["size_percent"]

    if mode == "custom-reference":
        text = str(signature.get("text", "")).strip()
        exact_text = ""
        if text.upper() not in OMIT_VALUES:
            exact_text = f' and preserve the exact text “{text}”'
        return (
            "Use the separate signature reference only for the signature mark"
            f"{exact_text}; reproduce it once at {placement}, about {size}% of sheet "
            f"width, in {color}, with {style}; never reuse it as decoration."
        )

    return (
        f'Render the exact verbatim signature “{signature["text"]}” once only at '
        f"{placement}, about {size}% of sheet width, in {color}, with {style}; "
        "preserve every character, space, symbol, and case."
    )


def compile_prompt(card: dict[str, Any]) -> str:
    source = card["source"]
    facts = card["facts"]
    camera = card["camera"]
    geometry = card["geometry"]
    color = card["light_color"]
    sheet = card["sheet"]

    return f"""REFERENCE-IMAGE TRANSFORMATION. Use the supplied architecture photo ({source['image']}) as authoritative geometry and viewpoint. Create one {source['output']} architectural field-sketch sheet on neutral white paper with faint low-contrast fibers. Keep the same subject, site relationships, and camera view.

SOURCE LOCK — Preserve viewpoint {camera['viewpoint']}; horizon {camera['horizon']}; vertical behavior {camera['verticals']}; vanishing {camera['vanishing']}; silhouette {geometry['silhouette']}; masses {geometry['major_masses']}; floors {geometry['floors']}; bays and grid {geometry['bays_grid']}; openings {geometry['openings']}; roofline {geometry['roofline']}; identity {joined(geometry['identity_features'])}; materials {joined(geometry['material_boundaries'])}. Keep {joined(geometry['must_keep'])}. Treat {geometry['ambiguity']} as unresolved; retain {camera['crop_occlusion']}.

SHEET — Place the main view {sheet['subject_envelope']} with 6–10% calm margins and 72–82% of attention. Protect {joined(sheet['protected_zones'])}. Add only {joined(sheet['insets'])}.

MEDIUM — Charcoal-black pen plus graphite; line roles 1.0 / 0.55–0.75 / 0.25–0.45; human overshoot, searching doubles, erased guides, dry grain, graphite rub and smudge without geometric drift.

COLOR — Leave at least 80% neutral white. Use cool gray-blue at {target(color['cool_blue'])}, 8–18%; warm yellow at {target(color['warm_yellow'])}, no more than 3%; dusty pink or muted purple at {target(color['pink_purple'])}, no more than 2%. Use broken watery edges and no global tint. Light: {color['light_direction']}; value structure: {color['value_structure']}.

ANNOTATIONS — Use only {joined(sheet['notes'])} as short factual labels. {fact_rule('date/time label', facts['date_time'])} {fact_rule('weather label', facts['weather'])} Use language {source['language']}. Omit optional text rather than render gibberish.

LOCATION LOCK — {location_rule(card)} Never print candidates, coordinates, private addresses, source paths, usernames, or unverified proper nouns.

SIGNATURE LOCK — {signature_rule(card)} Do not translate, spell-correct, normalize case, duplicate, relocate, recolor, replace, or invent a default signature.

FORBID — Structural or perspective drift; invented detail or location; squeezed or warped architecture; generic filters; sepia; yellow or cream paper; parchment; kraft; vintage postcards; scrapbook or travel decoration; dense journaling; cartoon; thick marker; glossy concept art; photorealistic paint-over; saturated floods; gibberish; invented signage; and extra signature-like marks.

Silently compare source, location, and signature locks before rendering. Reduce drawing scale or annotation count rather than distort architecture."""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("card", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    try:
        card = load_card(args.card)
    except ValueError as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        return 1

    errors = validate_card(card)
    if errors:
        print("INVALID CARD:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    prompt = compile_prompt(card)
    if args.output:
        args.output.write_text(prompt + "\n", encoding="utf-8")
        print(f"WROTE: {args.output}")
    else:
        print(prompt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
