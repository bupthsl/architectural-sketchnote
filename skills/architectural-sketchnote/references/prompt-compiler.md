# Prompt Compiler

Compile in this order:

1. reference-image transformation and roles;
2. source and camera locks;
3. sheet hierarchy and protected zones;
4. drawing medium;
5. watercolor budget;
6. annotations and text behavior;
7. selected location rule;
8. signature rule;
9. prohibitions;
10. silent source comparison.

## Location rule

- Render only `location.selected_label` when confidence is `user-provided`, `metadata-confirmed`, `visually-confirmed`, or `high`.
- Omit all location text for `medium`, `low`, `unconfirmed`, `mode: omit`, or label `OMIT`.
- Never compile candidates, evidence prose, raw coordinates, private addresses, usernames, or source paths into the image prompt.

## Signature rule

- `omit`: render no signature, watermark, logo, initials, or signature-like flourish.
- `custom-text`: render the configured text once, preserving every character, case, space, and symbol.
- `custom-reference`: pass a separate signature image; use it only for the mark's shape and reproduce it once.
- Never invent a default signature.

## Canonical prompt

```text
REFERENCE-IMAGE TRANSFORMATION. Use the supplied architecture photo as authoritative geometry and viewpoint. Create one [OUTPUT] architectural field-sketch sheet on neutral white paper with faint fibers.

SOURCE LOCK — Preserve [CAMERA, HORIZON, VERTICALS, VANISHING, SILHOUETTE, MASSES, FLOORS, BAYS, OPENINGS, ROOFLINE, IDENTITY, MATERIALS, MUST KEEP]. Treat [AMBIGUITY] as unresolved and retain [OCCLUSION].

SHEET — [SUBJECT ENVELOPE], 6–10% calm margins, 72–82% of attention. Protect [ZONES]. Add only [INSETS].

MEDIUM — Charcoal-black pen and graphite; line roles 1.0 / 0.55–0.75 / 0.25–0.45; human overshoot, searching doubles, erased guides, dry grain, rub, and smudge without geometric drift.

COLOR — At least 80% neutral white; cool gray-blue 8–18% at [TARGET]; warm yellow no more than 3%; dusty pink or muted purple no more than 2%; broken watery edges and no global tint.

ANNOTATIONS — Use only [NOTES] as short factual labels. Omit uncertain or malformed optional text.

LOCATION LOCK — [SELECTED LABEL OR OMIT RULE]. Render no candidate, coordinate, private address, or unverified proper noun.

SIGNATURE LOCK — [OMIT OR EXACT CUSTOM RULE]. No translation, correction, duplication, relocation, recoloring, substitution, or invented default.

FORBID — Structural or perspective drift, invented hidden detail, squeezed architecture, generic filters, sepia, yellow paper, parchment, kraft, scrapbook or travel decoration, cartoon, glossy concept art, photorealistic paint-over, saturated floods, gibberish, and extra signature marks.

Silently compare the result with the original source. Reduce drawing scale or notes rather than distort architecture.
```

Exact dates or times require user input or reliable metadata. Visible categories such as `dusk`, `night`, or `overcast` must remain labeled observations. Remove optional notes before risking malformed selected-location or signature text.
