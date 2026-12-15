#!/usr/bin/env python3
"""Generate a Bill of Quantities from a JSON list of items.

Input JSON: [{"description": "...", "unit": "m3", "quantity": 10, "rate": 350}, ...]
Output: Markdown table (default) or CSV, with subtotal, contingency and tax.
Rates are whatever currency the user supplies; the script never invents rates.
"""
import argparse, csv, io, json, sys

def build(items, contingency_pct=0.0, tax_pct=0.0, currency=""):
    rows, subtotal = [], 0.0
    for i, it in enumerate(items, 1):
        qty, rate = float(it["quantity"]), float(it["rate"])
        if qty < 0 or rate < 0: raise ValueError(f"item {i}: quantity/rate must be >= 0")
        amount = qty * rate
        subtotal += amount
        rows.append({"no": i, "description": it["description"], "unit": it.get("unit", ""),
                     "quantity": qty, "rate": rate, "amount": round(amount, 2)})
    contingency = subtotal * contingency_pct/100
    tax = (subtotal + contingency) * tax_pct/100
    return {"items": rows, "subtotal": round(subtotal, 2),
            "contingency_pct": contingency_pct, "contingency": round(contingency, 2),
            "tax_pct": tax_pct, "tax": round(tax, 2),
            "grand_total": round(subtotal + contingency + tax, 2), "currency": currency}

def to_markdown(b):
    cur = (b["currency"] + " ") if b["currency"] else ""
    lines = ["| No | Description | Unit | Qty | Rate | Amount |",
             "|---:|---|---|---:|---:|---:|"]
    for r in b["items"]:
        lines.append(f"| {r['no']} | {r['description']} | {r['unit']} | {r['quantity']:g} | {r['rate']:,.2f} | {r['amount']:,.2f} |")
    lines.append(f"| | **Subtotal** | | | | **{cur}{b['subtotal']:,.2f}** |")
    if b["contingency_pct"]:
        lines.append(f"| | Contingency ({b['contingency_pct']:g}%) | | | | {b['contingency']:,.2f} |")
    if b["tax_pct"]:
        lines.append(f"| | Tax ({b['tax_pct']:g}%) | | | | {b['tax']:,.2f} |")
    lines.append(f"| | **Grand total** | | | | **{cur}{b['grand_total']:,.2f}** |")
    return "\n".join(lines)

def to_csv(b):
    buf = io.StringIO(); w = csv.writer(buf)
    w.writerow(["no","description","unit","quantity","rate","amount"])
    for r in b["items"]:
        w.writerow([r["no"], r["description"], r["unit"], r["quantity"], r["rate"], r["amount"]])
    w.writerow(["","","","","subtotal",b["subtotal"]])
    w.writerow(["","","","","grand_total",b["grand_total"]])
    return buf.getvalue().strip()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", help="JSON file of items (default: stdin)")
    p.add_argument("--format", choices=["markdown","csv","json"], default="markdown")
    p.add_argument("--contingency-pct", type=float, default=0.0)
    p.add_argument("--tax-pct", type=float, default=0.0)
    p.add_argument("--currency", default="")
    a = p.parse_args()
    raw = open(a.input).read() if a.input else sys.stdin.read()
    b = build(json.loads(raw), a.contingency_pct, a.tax_pct, a.currency)
    print({"markdown": to_markdown, "csv": to_csv,
           "json": lambda x: json.dumps(x, indent=2)}[a.format](b))

if __name__ == "__main__":
    main()
