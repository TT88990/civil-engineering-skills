---
name: masonry-finishes
description: Brick counts and mortar volume for walls, plaster cement/sand quantities, and tile counts/boxes. Use for brickwork, plastering and tiling estimates.
---

# Masonry & Finishes

Run the bundled script for every number; do not calculate in your head.
Output is JSON (or Markdown for document generators) — quote it with its units.

## Examples

```bash
python3 scripts/masonry.py bricks --wall-length-m 5 --wall-height-m 3 --wall-thickness-m 0.215
python3 scripts/masonry.py plaster --area-m2 40 --thickness-mm 12
python3 scripts/masonry.py tiles --area-m2 24 --tile-l-mm 600 --tile-w-mm 600 --tiles-per-box 4
```

## Notes

Default brick 215x65x102.5 mm with 10 mm joints; mortar dry factor 1.30. State brick size/joint assumptions; local brick sizes vary by country.

Estimating aid only: quantities must be checked by a qualified engineer
before ordering, pricing or construction.
