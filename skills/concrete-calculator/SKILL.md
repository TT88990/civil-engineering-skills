---
name: concrete-calculator
description: Convert a concrete volume into cement bags, sand, aggregate and water for nominal mixes M5-M25. Use after a takeoff when the user asks for material quantities or ordering amounts.
---

# Concrete Calculator

Run the bundled script for every number; do not calculate in your head.
Output is JSON (or Markdown for document generators) — quote it with its units.

## Examples

```bash
python3 scripts/concrete.py --volume-m3 3.78 --grade M20
```

## Notes

Nominal-mix method with dry-volume factor 1.54; suitable for estimating/ordering, not a substitute for a designed mix. Default w/c 0.5, 50 kg bags. Report grade and assumptions.

Estimating aid only: quantities must be checked by a qualified engineer
before ordering, pricing or construction.
