# OriMeowMeow Codex Pet

OriMeowMeow is a custom Codex pet for Orion, nicknamed Ori: a lean ivory-white leopard-cat boy with blue eyes, small ears, a dark-brown ringed tail, forehead chuan stripes, and spotted lower legs.

Ori is not a soft mascot. He is serious, clever, a little sharp-tongued, and built to sit beside focused work.

![OriMeowMeow preview](assets/previews/poster.webp)

## Install

Clone or download this project, then run:

```bash
./scripts/install.sh
```

This installs the pet into:

```text
~/.codex/pets/orimeowmeow
```

You can also install manually:

```bash
mkdir -p ~/.codex/pets/orimeowmeow
cp pet.json spritesheet.webp preview.webp ~/.codex/pets/orimeowmeow/
```

## Files

- `pet.json`: Codex pet manifest.
- `spritesheet.webp`: final 9-row spritesheet.
- `preview.webp`: preview strip.
- `assets/previews/`: contact sheet, GIF previews, and share images.
- `docs/actions.md`: row-by-row action mapping.
- `scripts/install.sh`: local installer.
- `scripts/validate.py`: lightweight asset validator.

## Sprite Format

- Cell size: `192 x 208`
- Grid: `9 rows x 8 columns`
- Atlas size: `1536 x 1872`
- Background: transparent
- Format: WebP

## Current Notes

- `running-left` uses Ori carrying his favorite rabbit-tail toy.
- Hover behavior uses the grooming animation.
- The former grooming-style row was swapped to the jumping animation.

## Motion Previews

| Running left | Hover grooming | Running / jumping |
| --- | --- | --- |
| ![running-left](assets/previews/running-left-rabbit.gif) | ![hover-grooming](assets/previews/hover-grooming.gif) | ![running-jumping](assets/previews/running-jumping.gif) |

## Validate

```bash
python3 scripts/validate.py
```
