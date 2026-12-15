---
name: rebar-calculator
description: Reinforcement bar unit weight (d^2/162), total weight for a bar schedule line, lap length, and stirrup cutting length/count/weight. Use for rebar ordering, BBS checks and tonnage estimates.
---

# Rebar Calculator

Run the bundled script for every number; do not calculate in your head.
Output is JSON (or Markdown for document generators) — quote it with its units.

## Examples

```bash
python3 scripts/rebar.py bar --diameter-mm 16 --length-m 6 --count 40
python3 scripts/rebar.py stirrups --beam-width-mm 300 --beam-depth-mm 600 --cover-mm 40 --stirrup-dia-mm 10 --beam-length-m 6 --spacing-mm 150
python3 scripts/rebar.py lap --diameter-mm 20 --factor 40
```

## Notes

Lengths in metres for bars, mm for section/stirrup inputs. Lap factor default 40d is a common tension-lap default only; confirm against the governing code and drawings.

Estimating aid only: quantities must be checked by a qualified engineer
before ordering, pricing or construction.
