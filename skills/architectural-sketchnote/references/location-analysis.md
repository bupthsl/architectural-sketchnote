# Location Analysis

Infer the most specific defensible public label while keeping candidates separate from text that is safe to print.

## Evidence channels

| Channel | Strong evidence | Supporting evidence only |
|---|---|---|
| User | explicit public building, landmark, district, or city | broad trip context |
| Metadata | valid GPS resolved to a public place | filename, folder, timezone |
| Visible text | clear building, street, or transit name | partial or uncertain OCR |
| Landmark | unique geometry with matching surroundings | generic architectural resemblance |
| Spatial relation | multiple anchors in the correct order and overlap | one landmark-like object |
| Urban form | distinctive public coastline, terrain, rail, or road pattern | vegetation, weather, facade type |
| External verification | official or map evidence matching visible facts | unsourced captions or reposts |

Filename, source path, language, architectural style, weather, or vegetation alone never proves an exact location.

## Decision sequence

1. Record the user's public-place claim and any visible conflict.
2. Inspect accessible metadata without altering the source. Treat raw GPS as sensitive input.
3. Read only genuinely legible public signs. Keep uncertain OCR as a candidate clue.
4. List at most five candidates with support and contradictions.
5. Compare landmark geometry, neighboring masses, skyline order, shoreline, terrain, transit, and road relationships.
6. Independently verify a visually inferred building, landmark, street, or district when external tools are available.
7. Select the narrowest safe label. Coarsen when exactness weakens.
8. Omit location text when ambiguity or conflict remains.

## Confidence and rendering

| Confidence | Minimum basis | Artwork behavior |
|---|---|---|
| `user-provided` | explicit public label with no unresolved conflict | render verbatim |
| `metadata-confirmed` | valid metadata resolved to a privacy-safe public label | render selected label |
| `visually-confirmed` | unique public landmark or sign plus two matching anchors | render selected label |
| `high` | two independent evidence channels agree | render selected label |
| `medium` | one strong or several correlated weak clues | do not render exact candidate; coarsen or omit |
| `low` | generic resemblance or context | omit |
| `unconfirmed` | no usable or conflicting evidence | omit |

`medium` becomes renderable only when a broader label independently reaches `high`. Store the broader label as selected and retain the exact guess only as a candidate.

## Granularity and privacy

Use `building`, `landmark`, `street`, `district`, `city`, `region`, `country`, or `omit`.

- Prefer public landmarks only when uniquely established.
- Never infer or print a private unit, residence, hotel room, access code, or personal address.
- Never print raw coordinates by default.
- Do not expose the source file path, username, device owner, or album/folder name.
- Strip evidence prose from the image prompt after choosing the label.

## Decision object

```json
{
  "mode": "auto",
  "selected_label": "OMIT",
  "confidence": "unconfirmed",
  "granularity": "omit",
  "evidence": [],
  "candidates": [],
  "conflicts": [],
  "external_verification": "unavailable",
  "privacy": "public-landmark-or-coarser"
}
```

If a user label visibly conflicts with a unique scene, verify a correction only at renderable confidence and disclose it. Otherwise omit the image label and ask for clarification.
