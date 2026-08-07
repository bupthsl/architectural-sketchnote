---
name: architectural-sketchnote
description: >-
  Transform user-supplied architecture, streetscape, interior, landscape-architecture, and urban-view photos into faithful 9:16 architectural field-sketch sheets with neutral-white paper, black pen and graphite linework, restrained cool watercolor, sparse analysis diagrams, evidence-based public location labels, and optional user-defined signatures. Use when Codex is asked to redraw, restyle, annotate, geolocate, or generate an architect's on-site sketch or architectural-analysis board from one or more source images. Preserve the source geometry, viewpoint, structure, facade rhythm, site relationships, and visible text; do not use for architectural redesign unless the redesign itself is explicitly requested.
---

# Architectural Sketchnote

Turn architecture photographs into restrained field-sketch analysis sheets. Treat the main source image as a geometry contract, not loose inspiration.

## Defaults

- Output: 9:16 portrait on neutral-white paper.
- Location: analyze automatically, but print only a high-confidence public label.
- Signature/watermark: omit unless the user explicitly requests text or supplies a signature reference.
- Language: follow the user's language; keep image text sparse.
- Variants: create one strong result per source unless variants are requested.

Require at least one accessible source image. If it cannot be opened, ask for reattachment instead of generating from memory.

Interpret concise overrides directly:

- `签名：Ming` or `sign as Ming` → exact custom text, once.
- an attached mark explicitly identified as a signature → use it only as a signature reference.
- `不要签名` or no signature instruction → render no signature or watermark.
- `地点不要写` → analyze if useful, but omit location text from the artwork.
- an explicit output ratio or paper color → honor it unless it conflicts with source fidelity; otherwise use the default sheet.

## Load references

1. Read [references/style-dna.md](references/style-dna.md) for every generation or edit.
2. Read [references/scene-analysis.md](references/scene-analysis.md) while inspecting each source.
3. Read [references/location-analysis.md](references/location-analysis.md) unless location analysis is disabled.
4. Read [references/prompt-compiler.md](references/prompt-compiler.md) before composing the image prompt.
5. Read [references/failure-correction.md](references/failure-correction.md) only when quality control finds a defect.

## Workflow

### 1. Assign image roles

Open every input at useful detail and label it as one of:

- `main-source`: authoritative geometry, viewpoint, crop, and site relationships;
- `supporting-view`: material or occlusion evidence only;
- `signature-reference`: signature shape only, never architecture style or location.

Choose one main camera. Never merge viewpoints unless the user explicitly requests a composite.

### 2. Build a Scene Analysis Card

Follow [references/scene-analysis.md](references/scene-analysis.md). Record visible facts, camera and geometry locks, protected features, uncertainty, color targets, sheet plan, location decision, and resolved signature mode.

For structured workflows, validate and compile a JSON card:

```bash
python3 scripts/validate_scene_card.py card.json
python3 scripts/compile_prompt.py card.json
```

### 3. Decide location safely

Follow [references/location-analysis.md](references/location-analysis.md). Prefer user-provided public labels and valid metadata, then readable public signage, unique landmarks, spatial relationships, and independent verification.

- Print only one selected label at renderable confidence.
- Coarsen building → landmark → district → city → region when exactness is weak.
- Omit all place text when evidence conflicts or remains uncertain.
- Never print raw coordinates, private addresses, room numbers, residences, or source file paths.

### 4. Compile and generate

Follow [references/prompt-compiler.md](references/prompt-compiler.md). Apply this priority:

1. source identity and geometry;
2. camera and perspective;
3. main-view legibility;
4. white-paper layout;
5. line and wash system;
6. evidence-backed location;
7. optional signature;
8. atmosphere and secondary notes.

Use an image generation or editing tool that consumes the actual source image. Prefer 1080 × 1920 or the nearest native 9:16 size. Reduce drawing scale or annotation count rather than squeezing, stretching, or cropping identity features.

### 5. Enforce fidelity

Reject unrequested changes to silhouette, mass count, proportions, floor or bay rhythm, openings, roofline, facade grid, material boundaries, camera side, horizon, vanishing, near/far relationships, entrance, canopy, bridge, arcade, stair, shoreline, skyline order, or visible landmark features.

Simplify only ambiguous micro-textures and illegible tiny signs. Preserve uncertain signage as unlabeled graphic shapes; never invent a brand or project name. Do not straighten, symmetrize, redesign, or complete hidden architecture.

### 6. Quality control

Inspect the result at full resolution. Pass only when:

1. the same subject and viewpoint are recognizable without annotations;
2. geometry, perspective, overlap, and site relationships match the source;
3. the sheet uses intentional white space and faint neutral fibers;
4. line hierarchy feels hand-drawn without structural wobble;
5. watercolor stays within the specified budgets;
6. location text equals the selected public label or is absent;
7. notes are sparse, factual, readable, and outside protected zones;
8. signature behavior exactly matches `omit`, `custom-text`, or `custom-reference`;
9. no prohibited filters, paper aging, scrapbook devices, invented text, or extra marks appear.

Do not deliver a structural, location, privacy, or signature failure. Use [references/failure-correction.md](references/failure-correction.md), regenerate from the original source, and recheck.

## Core visual locks

- Neutral-white paper, visually near RGB 245–255, with faint low-contrast fibers.
- Calm outer margin 6–10%; main view about 72–82% of attention.
- Two to four useful inset studies; usually six to ten short notes.
- Charcoal-black pen and graphite with line roles 1.0 / 0.55–0.75 / 0.25–0.45.
- Cool gray-blue wash 8–18%; warm yellow at real light sources no more than 3%; dusty pink or muted purple no more than 2%; white paper at least 80%.
- Preserve overshoot, searching doubles, erased construction, graphite rub, dry grain, broken wash edges, and localized smudge without confusing the building.

## Text and signature locks

- Print only user-provided or evidence-backed proper nouns.
- Use exact text once; omit an optional label rather than render gibberish.
- Exact date or time requires user input or reliable metadata. Visible categories such as `dusk` or `overcast` must remain observations.
- Default signature mode is `omit` with count `0`.
- `custom-text` is verbatim Unicode, case-sensitive, single-line, 1–32 visible characters, once.
- `custom-reference` uses a separate input only for the mark's shape, once.
- Active signature size is 2–12% of sheet width. Never add an unrequested default signature.

## Hard prohibitions

Forbid sepia, cream or yellow paper, parchment, kraft, aged maps, heavy vignette, global photo filters, photorealistic paint-over, cartoon or manga, thick marker outlines, glossy concept art, ornate calligraphy unless requested for the signature, travel stamps, tickets, tape, stickers, polaroids, coffee stains, decorative maps, dense journaling, fake coordinates, private addresses, fake projects or places, invented structure, malformed text, and extra signature-like marks.

## Delivery

Return the image and a compact note stating:

- selected location, confidence, and granularity—or why location was omitted;
- signature mode, exact content/reference, and placement—or confirmation of omission;
- final saved path and generation mode when applicable.

If the user asks only for a prompt, Scene Analysis Card, location analysis, or review, return that artifact without generating an image.
