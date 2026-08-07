# Contributing

Thank you for helping improve Architectural Sketchnote.

## Before opening a pull request

1. Keep the Skill general and source-faithful.
2. Do not add a fixed personal signature, brand, location, language, or creator identity.
3. Keep the default signature mode set to `omit`.
4. Keep exact location labels evidence-based and privacy-safe.
5. Add or update an evaluation case for behavior changes.
6. Run the validation commands below.

```bash
python3 skills/architectural-sketchnote/scripts/validate_scene_card.py \
  skills/architectural-sketchnote/evals/sample-card.json

python3 skills/architectural-sketchnote/scripts/compile_prompt.py \
  skills/architectural-sketchnote/evals/sample-card.json >/dev/null

python3 -m py_compile \
  skills/architectural-sketchnote/scripts/validate_scene_card.py \
  skills/architectural-sketchnote/scripts/compile_prompt.py
```

## Privacy and source material

Do not commit:

- personal photographs or handwriting samples without permission;
- raw GPS coordinates or private addresses;
- usernames, home-directory paths, device names, or album names;
- API keys, tokens, cookies, credentials, or private repository URLs;
- copyrighted visual examples without a redistribution-safe license.

Use synthetic, anonymized, public-domain, or appropriately licensed fixtures for tests and documentation.

## Pull request scope

Prefer focused changes. Explain the user scenario, expected behavior, failure being prevented, and tests performed. Avoid bundling unrelated style changes with schema or privacy changes.
