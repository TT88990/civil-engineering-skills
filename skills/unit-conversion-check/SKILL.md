---
name: unit-conversion-check
description: Convert between SI/imperial units for length, area, volume, mass, force and pressure, and verify a unit matches the expected dimension. Use before reporting any converted quantity; cross-dimension conversions are refused.
---

# Unit Conversion & Check

Run the bundled script for every number; do not calculate in your head.
Output is JSON (or Markdown for document generators) — quote it with its units.

## Examples

```bash
python3 scripts/units.py convert --value 25 --from MPa --to psi
python3 scripts/units.py check --unit m3 --expect volume
```

## Notes

If conversion raises a dimension mismatch, stop and re-examine the quantity instead of forcing a number.

Estimating aid only: quantities must be checked by a qualified engineer
before ordering, pricing or construction.
