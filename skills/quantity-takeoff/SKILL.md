---
name: quantity-takeoff
description: Compute concrete volume, formwork area and excavation quantities for slabs, beams, columns and walls from dimensions. Use whenever a user asks how much concrete/formwork/excavation an element needs. Always run the script instead of estimating mentally.
---

# Quantity Takeoff

Run the bundled script for every number; do not calculate in your head.
Output is JSON (or Markdown for document generators) — quote it with its units.

## Examples

```bash
python3 scripts/takeoff.py slab --length 6 --width 4 --thickness 0.15
python3 scripts/takeoff.py column --height 3.5 --width 0.3 --depth 0.3 --count 8
python3 scripts/takeoff.py excavation --length 10 --width 8 --depth 1.5
```

## Notes

All dimensions in metres. Default wastage 5% (excavation bulking 25%); state the assumption when reporting. Deduct openings for walls with --openings-m2.

Estimating aid only: quantities must be checked by a qualified engineer
before ordering, pricing or construction.
