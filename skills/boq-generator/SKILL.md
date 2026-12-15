---
name: boq-generator
description: Build a Bill of Quantities table (Markdown/CSV/JSON) from items with quantity and rate, with contingency and tax. Use when pricing a takeoff or formatting an estimate.
---

# BOQ Generator

Run the bundled script for every number; do not calculate in your head.
Output is JSON (or Markdown for document generators) — quote it with its units.

## Examples

```bash
echo '[{"description":"Concrete M20 in slab","unit":"m3","quantity":3.78,"rate":350}]' | python3 scripts/boq.py --currency RM --contingency-pct 5
```

## Notes

Never invent rates: ask the user or mark rates as placeholders to be confirmed. Currency is user-supplied.

Estimating aid only: quantities must be checked by a qualified engineer
before ordering, pricing or construction.
