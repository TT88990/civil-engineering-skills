#!/usr/bin/env python3
"""Generate a daily site diary / daily progress report in Markdown from JSON.

Input JSON fields (all optional except date):
{"date":"2026-12-15","project":"...","weather_am":"Fine","weather_pm":"Rain 14:00-16:00",
 "manpower":{"site_agent":1,"workers":24},"plant":["Excavator x1"],
 "work_done":["Cast slab B2, 38 m3"],"materials_received":["Rebar T16, 2.1 t"],
 "delays":["Rain stopped concreting 2 h"],"safety":["Toolbox talk held"],
 "visitors":["Consultant inspection"],"remarks":"..."}
"""
import argparse, json, sys

def render(d):
    if "date" not in d: raise ValueError("date is required")
    out = [f"# Site Diary — {d['date']}"]
    if d.get("project"): out.append(f"**Project:** {d['project']}")
    out.append("\n## Weather")
    out.append(f"- Morning: {d.get('weather_am','-')}")
    out.append(f"- Afternoon: {d.get('weather_pm','-')}")
    if d.get("manpower"):
        out.append("\n## Manpower")
        total = 0
        for role, n in d["manpower"].items():
            out.append(f"- {role.replace('_',' ').title()}: {n}"); total += int(n)
        out.append(f"- **Total: {total}**")
    for key, title in [("plant","Plant & Equipment"),("work_done","Work Done"),
                       ("materials_received","Materials Received"),("delays","Delays / Issues"),
                       ("safety","Safety"),("visitors","Visitors / Inspections")]:
        if d.get(key):
            out.append(f"\n## {title}")
            out += [f"- {x}" for x in d[key]]
    if d.get("remarks"): out.append(f"\n## Remarks\n{d['remarks']}")
    out.append("\n---\nPrepared by: ____________   Checked by: ____________")
    return "\n".join(out)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", help="JSON file (default: stdin)")
    a = p.parse_args()
    raw = open(a.input).read() if a.input else sys.stdin.read()
    print(render(json.loads(raw)))

if __name__ == "__main__":
    main()
