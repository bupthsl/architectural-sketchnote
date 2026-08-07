# Scene Analysis Card

Build one card per main source. Record visible facts, uncertainty, location evidence, geometry locks, and signature behavior before writing the image prompt.

## Markdown template

```markdown
# Scene Analysis Card
SOURCE: image role; supporting images; output; language
FACTS: public building/project if confirmed; exact or observed date/time; exact or observed weather
LOCATION: mode; selected label; confidence; granularity; evidence; candidates; conflicts; verification; privacy
CAMERA: viewpoint; horizon; vertical behavior; vanishing; crop and occlusion
GEOMETRY: silhouette; masses; floors; bays; openings; roofline; identity; materials; must keep; ambiguity
LIGHT/COLOR: direction; values; cool blue; warm yellow; pink-purple
SHEET: subject envelope; protected zones; 2–4 insets; 1–10 short notes
SIGNATURE: omit, custom-text, or custom-reference; exact text/reference; placement; style; color; size; count
UNCERTAINTIES: facts and text that must not be invented
```

## JSON example

```json
{
  "source": {
    "image": "attached-image-1",
    "output": "9:16 portrait",
    "language": "en"
  },
  "facts": {
    "building": "UNCONFIRMED",
    "date_time": "observed dusk",
    "weather": "observed overcast"
  },
  "location": {
    "mode": "auto",
    "selected_label": "OMIT",
    "confidence": "unconfirmed",
    "granularity": "omit",
    "evidence": [],
    "candidates": [],
    "conflicts": [],
    "external_verification": "unavailable",
    "privacy": "public-landmark-or-coarser"
  },
  "camera": {
    "viewpoint": "street-level oblique view",
    "horizon": "below center",
    "verticals": "mild upward convergence",
    "vanishing": "facade recedes toward upper right",
    "crop_occlusion": "tree canopy overlaps the upper corner"
  },
  "geometry": {
    "silhouette": "long low volume beneath a stepped roof",
    "major_masses": "main hall, recessed entrance, side wing",
    "floors": "two visible levels",
    "bays_grid": "regular structural bays with one wider entrance bay",
    "openings": "tall glazed panels and narrow side windows",
    "roofline": "stepped roof with a shallow overhang",
    "identity_features": ["wide recessed entrance", "stepped roof", "corner canopy"],
    "material_boundaries": ["pale concrete", "dark glazing", "metal canopy"],
    "must_keep": ["bay rhythm", "entrance position", "tree overlap"],
    "ambiguity": "small distant signs are illegible"
  },
  "light_color": {
    "light_direction": "diffuse sky light",
    "value_structure": "pale walls against dark glazing",
    "cool_blue": "selected glazing and cast shadows",
    "warm_yellow": "entrance lights only",
    "pink_purple": "OMIT"
  },
  "sheet": {
    "subject_envelope": "centered at 78% sheet width",
    "protected_zones": ["roofline", "entrance", "tree overlap"],
    "insets": ["entrance section", "facade-bay study", "material swatches"],
    "notes": ["entry", "bay rhythm", "canopy", "glass", "shadow", "massing"],
    "signature": {
      "mode": "omit",
      "text": "OMIT",
      "reference_image": "OMIT",
      "placement": "lower-right",
      "style": "small freehand graphite",
      "color": "charcoal graphite",
      "size_percent": 5,
      "count": 0
    }
  },
  "uncertainties": ["exact project and location are not established"]
}
```

Signature modes are `omit`, `custom-text`, and `custom-reference`. Active signatures have count `1`; `omit` has count `0`. Custom text must contain 1–32 visible characters on one line. Active size must be 2–12% of sheet width.
