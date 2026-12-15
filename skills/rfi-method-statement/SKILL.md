---
name: rfi-method-statement
description: Generate a Request for Information or a method statement document in Markdown from JSON. Use when drafting site correspondence or work-method submissions.
---

# RFI & Method Statement

Run the bundled script for every number; do not calculate in your head.
Output is JSON (or Markdown for document generators) — quote it with its units.

## Examples

```bash
python3 scripts/documents.py rfi --input rfi.json
python3 scripts/documents.py method-statement --input ms.json
```

## Notes

Keep the query factual and reference drawing/spec numbers. Method statements must be reviewed and approved by the responsible engineer before work starts.

Estimating aid only: quantities must be checked by a qualified engineer
before ordering, pricing or construction.
