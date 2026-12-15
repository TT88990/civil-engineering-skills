#!/usr/bin/env python3
"""Unit conversion and dimensional sanity checks for civil engineering quantities.

Supported dimensions: length, area, volume, mass, force, pressure/stress.
Conversion refuses cross-dimension requests (e.g. m3 -> kg) so an agent
cannot silently mix incompatible units.
"""
import argparse, json

# factor = value in SI base unit (m, m2, m3, kg, N, Pa)
UNITS = {
 "mm": ("length", 0.001), "cm": ("length", 0.01), "m": ("length", 1.0),
 "km": ("length", 1000.0), "in": ("length", 0.0254), "ft": ("length", 0.3048),
 "mm2": ("area", 1e-6), "cm2": ("area", 1e-4), "m2": ("area", 1.0),
 "ha": ("area", 10000.0), "ft2": ("area", 0.09290304), "acre": ("area", 4046.8564224),
 "mm3": ("volume", 1e-9), "cm3": ("volume", 1e-6), "litre": ("volume", 0.001),
 "m3": ("volume", 1.0), "ft3": ("volume", 0.028316846592), "yd3": ("volume", 0.764554857984),
 "g": ("mass", 0.001), "kg": ("mass", 1.0), "t": ("mass", 1000.0), "lb": ("mass", 0.45359237),
 "n": ("force", 1.0), "kn": ("force", 1000.0), "mn": ("force", 1e6), "kgf": ("force", 9.80665),
 "pa": ("pressure", 1.0), "kpa": ("pressure", 1000.0), "mpa": ("pressure", 1e6),
 "n/mm2": ("pressure", 1e6), "kn/m2": ("pressure", 1000.0), "psi": ("pressure", 6894.757),
 "bar": ("pressure", 100000.0),
}

def norm(u): return u.strip().lower().replace(" ", "")

def convert(value, from_unit, to_unit):
    f, t = norm(from_unit), norm(to_unit)
    if f not in UNITS: raise ValueError(f"unknown unit: {from_unit}")
    if t not in UNITS: raise ValueError(f"unknown unit: {to_unit}")
    if UNITS[f][0] != UNITS[t][0]:
        raise ValueError(f"dimension mismatch: {from_unit} is {UNITS[f][0]}, "
                         f"{to_unit} is {UNITS[t][0]} — cannot convert")
    result = value * UNITS[f][1] / UNITS[t][1]
    return {"value": value, "from": from_unit, "to": to_unit,
            "dimension": UNITS[f][0], "result": round(result, 6)}

def check(quantity, expected_dimension):
    u = norm(quantity)
    if u not in UNITS: raise ValueError(f"unknown unit: {quantity}")
    ok = UNITS[u][0] == expected_dimension
    return {"unit": quantity, "dimension": UNITS[u][0],
            "expected": expected_dimension, "ok": ok}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("convert"); c.add_argument("--value", type=float, required=True)
    c.add_argument("--from", dest="from_unit", required=True); c.add_argument("--to", dest="to_unit", required=True)
    k = sub.add_parser("check"); k.add_argument("--unit", required=True)
    k.add_argument("--expect", required=True,
                   choices=["length","area","volume","mass","force","pressure"])
    a = p.parse_args()
    out = convert(a.value, a.from_unit, a.to_unit) if a.cmd == "convert" else check(a.unit, a.expect)
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
