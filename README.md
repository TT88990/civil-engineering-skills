# civil-engineering-skills

**Give your AI agent a site engineer's calculator.** A pack of agent skills
(Claude Code / Codex / any SKILL.md-compatible agent) for civil-engineering
quantity takeoff and site paperwork — where every number comes from a
deterministic Python script, not from the model doing mental arithmetic.

AI agents are great at drafting, but they hallucinate formulas, drop units
and misplace decimals when asked "how much concrete / rebar / bricks do I
need?". Each skill here tells the agent exactly which script to run, and the
script returns JSON with units and stated assumptions.

## Install

```bash
npx skills add TT88990/civil-engineering-skills
```

Or clone and point your agent at the `skills/` folder:

```bash
git clone https://github.com/TT88990/civil-engineering-skills.git
```

No third-party dependencies — every script is Python 3 standard library only.

## Skills

| Skill | What it does |
|---|---|
| `quantity-takeoff` | Concrete volume + formwork for slabs, beams, columns, walls; excavation with bulking |
| `concrete-calculator` | Cement bags, sand, aggregate, water for nominal mixes M5–M25 |
| `rebar-calculator` | Bar unit weight (d²/162), tonnage, lap length, stirrup cutting length & count |
| `masonry-finishes` | Brick counts + mortar, plaster quantities, tile counts & boxes |
| `boq-generator` | Bill of Quantities (Markdown/CSV/JSON) with contingency & tax |
| `site-diary` | Daily site diary / progress report from structured JSON |
| `rfi-method-statement` | RFI and method-statement documents from JSON |
| `unit-conversion-check` | SI/imperial conversion that refuses cross-dimension mistakes (m³ → kg) |

## Demo

Ask your agent: *"Slab 6 m × 4 m × 150 mm, M20 — how much concrete and how
many cement bags?"* It runs:

```bash
python3 skills/quantity-takeoff/scripts/takeoff.py slab --length 6 --width 4 --thickness 0.15
# {"element": "slab", "concrete_m3": 3.6, "concrete_with_wastage_m3": 3.78,
#  "formwork_m2": 27.0, "top_area_m2": 24.0}

python3 skills/concrete-calculator/scripts/concrete.py --volume-m3 3.78 --grade M20
# cement_bags ≈ 32, sand_m3 ≈ 1.67, aggregate_m3 ≈ 3.34, water_litres ≈ 800
```

Every script also works standalone from the command line — try `--help`.

## Tests

```bash
python3 -m unittest discover tests
```

Expected values are hand-checked (e.g. T16 bar = 1.5802 kg/m, 1 m³ M20 ≈
8.06 bags of cement at zero wastage).

## Disclaimer

These skills are **estimating aids** for students, site engineers, QSs and
small contractors. Nominal-mix quantities, default wastage/bulking factors
and lap-length defaults are stated assumptions, not design values.
**All quantities must be checked by a qualified engineer against the
drawings, specifications and governing code before ordering, pricing or
construction.** The authors accept no liability for quantities used without
such verification.

## License

MIT — see [LICENSE](LICENSE).
