---
name: site-diary
description: Generate a structured daily site diary / progress report in Markdown from JSON (weather, manpower, plant, work done, delays, safety). Use for daily reporting on site.
---

# Site Diary

Run the bundled script for every number; do not calculate in your head.
Output is JSON (or Markdown for document generators) — quote it with its units.

## Examples

```bash
echo '{"date":"2026-12-15","project":"Block A","weather_pm":"Rain 14:00-16:00","manpower":{"workers":24},"work_done":["Cast slab B2"]}' | python3 scripts/site_diary.py
```

## Notes

Only record facts the user provides; leave unknown fields out rather than inventing weather, manpower or progress.

Estimating aid only: quantities must be checked by a qualified engineer
before ordering, pricing or construction.
