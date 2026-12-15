#!/usr/bin/env python3
"""Generate RFI and method-statement documents in Markdown from JSON input.

RFI JSON: {"rfi_no":"RFI-001","project":"...","date":"2026-12-15","to":"Consultant",
 "from":"Contractor","subject":"...","drawing_ref":"S-101","question":"...",
 "proposed_solution":"...","impact":"...","response_required_by":"2026-12-20"}
Method statement JSON: {"title":"...","project":"...","scope":"...","references":[...],
 "materials":[...],"plant":[...],"manpower":[...],"sequence":["step 1",...],
 "quality_control":[...],"safety":[...],"environmental":[...]}
"""
import argparse, json, sys

def rfi(d):
    for f in ("subject", "question"):
        if f not in d: raise ValueError(f"{f} is required")
    out = [f"# Request for Information — {d.get('rfi_no','RFI-___')}"]
    for label, key in [("Project","project"),("Date","date"),("To","to"),("From","from"),
                       ("Subject","subject"),("Drawing / Spec Ref","drawing_ref"),
                       ("Response Required By","response_required_by")]:
        if d.get(key): out.append(f"**{label}:** {d[key]}")
    out.append(f"\n## Query\n{d['question']}")
    if d.get("proposed_solution"): out.append(f"\n## Contractor's Proposed Solution\n{d['proposed_solution']}")
    if d.get("impact"): out.append(f"\n## Cost / Time Impact if Unresolved\n{d['impact']}")
    out.append("\n## Consultant's Response\n_(to be completed)_\n\nSigned: ____________   Date: ____________")
    return "\n".join(out)

def method_statement(d):
    if "title" not in d: raise ValueError("title is required")
    out = [f"# Method Statement — {d['title']}"]
    if d.get("project"): out.append(f"**Project:** {d['project']}")
    if d.get("scope"): out.append(f"\n## 1. Scope of Work\n{d['scope']}")
    sections = [("references","References"),("materials","Materials"),("plant","Plant & Equipment"),
                ("manpower","Manpower")]
    n = 2
    for key, title in sections:
        if d.get(key):
            out.append(f"\n## {n}. {title}"); n += 1
            out += [f"- {x}" for x in d[key]]
    if d.get("sequence"):
        out.append(f"\n## {n}. Work Sequence"); n += 1
        out += [f"{i}. {x}" for i, x in enumerate(d["sequence"], 1)]
    for key, title in [("quality_control","Quality Control"),("safety","Safety & Health"),
                       ("environmental","Environmental Controls")]:
        if d.get(key):
            out.append(f"\n## {n}. {title}"); n += 1
            out += [f"- {x}" for x in d[key]]
    out.append("\n---\nPrepared by: ____________   Approved by: ____________   Date: ____________")
    return "\n".join(out)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("kind", choices=["rfi","method-statement"])
    p.add_argument("--input", help="JSON file (default: stdin)")
    a = p.parse_args()
    raw = open(a.input).read() if a.input else sys.stdin.read()
    d = json.loads(raw)
    print(rfi(d) if a.kind == "rfi" else method_statement(d))

if __name__ == "__main__":
    main()
