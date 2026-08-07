# Architectural Sketchnote

An open-source Codex Skill for transforming architecture and urban photographs into faithful, annotated architectural field-sketch sheets.

The Skill treats the source image as a geometry contract: it preserves viewpoint, massing, perspective, facade rhythm, material boundaries, landmark relationships, and important foreground elements while translating the photograph into neutral-white paper, black pen, graphite, restrained watercolor, and sparse architectural analysis.

## What it produces

- 9:16 portrait architectural field-sketch sheets by default
- neutral-white paper with faint low-contrast fibers
- charcoal-black pen and graphite line hierarchy
- restrained cool gray-blue watercolor
- small warm-yellow accents at real light sources
- optional dusty pink or muted-purple reflections
- two to four source-based architectural studies
- short factual annotations instead of decorative travel journaling
- evidence-based public location labels, or no location when uncertain
- no signature or watermark by default
- exact custom signature text or a supplied signature reference when requested

## Why this Skill is different

Most style-transfer prompts describe a mood but leave the model free to redesign the architecture. Architectural Sketchnote explicitly locks:

- camera side, eye level, convergence, and vanishing;
- silhouette, mass count, floor and bay rhythm;
- openings, roofline, entrance, canopy, bridge, arcade, and stair geometry;
- foreground objects, occlusions, skyline or shoreline order;
- the amount and placement of color;
- location confidence, privacy, text, and signature behavior.

If the portrait sheet becomes crowded, the Skill reduces the drawing scale or removes secondary notes instead of stretching the building.

## Privacy by default

- No signature or watermark is generated unless the user explicitly requests one.
- Raw GPS coordinates, private addresses, residences, room numbers, source paths, usernames, and album names are never printed.
- Location candidates stay in analysis and are not rendered.
- A location is printed only when one public label reaches high confidence.
- Uncertain signs and advertisements remain unlabeled graphic shapes rather than invented text.
- This repository contains no personal photographs, private paths, personal watermark, or travel history.

## Install

Clone the repository and copy the Skill directory into your Codex skills folder:

```bash
git clone https://github.com/bupthsl/architectural-sketchnote.git
cp -R architectural-sketchnote/skills/architectural-sketchnote "${CODEX_HOME:-$HOME/.codex}/skills/"
```

Reload Codex after installation if the Skill does not appear immediately.

You can also ask Codex to install the Skill from:

```text
https://github.com/bupthsl/architectural-sketchnote/tree/main/skills/architectural-sketchnote
```

## Use

Default—automatic public-location analysis and no signature:

```text
Use $architectural-sketchnote to transform this architecture photo into a faithful 9:16 annotated field-sketch sheet.
```

Custom signature:

```text
Use $architectural-sketchnote. Sign once as “Ming 2026” in small graphite at the lower left.
```

Signature reference:

```text
The first image is the architecture source. The second image is my signature reference. Use it once at the lower right and do not let it affect the drawing style.
```

No location label:

```text
Use $architectural-sketchnote. Analyze the scene but do not print any location, signature, or watermark.
```

中文调用示例：

```text
使用 $architectural-sketchnote，把这张建筑照片生成 9:16 白纸建筑手绘分析图；自动判断公共地点，不确定就不要写；不要签名或水印。
```

## Workflow

1. Inspect the source at useful detail and assign image roles.
2. Build a Scene Analysis Card.
3. Select or omit a privacy-safe public location label.
4. Compile a source-locked prompt.
5. Generate from the actual source image.
6. Inspect the result at full resolution.
7. Regenerate from the original source if geometry, text, location, or signature fails.

The optional Python utilities validate a JSON Scene Analysis Card and compile a deterministic image prompt:

```bash
python3 skills/architectural-sketchnote/scripts/validate_scene_card.py \
  skills/architectural-sketchnote/evals/sample-card.json

python3 skills/architectural-sketchnote/scripts/compile_prompt.py \
  skills/architectural-sketchnote/evals/sample-card.json
```

The utilities use only the Python standard library.

## Repository layout

```text
architectural-sketchnote/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
└── skills/
    └── architectural-sketchnote/
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── references/
        ├── scripts/
        └── evals/
```

## Requirements

- Codex with an image generation or image editing capability
- an accessible source image
- optional web or map access when an exact public location needs verification
- Python 3 only when using the validation and prompt-compilation utilities

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Do not submit private photographs, raw GPS coordinates, personal file paths, access credentials, or handwriting samples without explicit permission and a redistribution-safe license.

## License

MIT. See [LICENSE](LICENSE).
