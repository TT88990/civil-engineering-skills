#!/usr/bin/env python3
"""Deterministic quantity takeoff for common concrete elements (SI units)."""
import argparse, json, math

def positive(name, v):
    if v <= 0: raise ValueError(f"{name} must be > 0")
    return v

def slab(length, width, thickness, wastage_pct=5.0):
    vol = length * width * thickness
    return {"element": "slab", "concrete_m3": round(vol, 4),
            "concrete_with_wastage_m3": round(vol * (1 + wastage_pct/100), 4),
            "formwork_m2": round(length*width + 2*(length+width)*thickness, 4),
            "top_area_m2": round(length*width, 4)}

def beam(length, width, depth, wastage_pct=5.0):
    vol = length * width * depth
    return {"element": "beam", "concrete_m3": round(vol, 4),
            "concrete_with_wastage_m3": round(vol * (1 + wastage_pct/100), 4),
            "formwork_m2": round(length*(width + 2*depth), 4)}

def column(height, width, depth, count=1, wastage_pct=5.0):
    vol = height * width * depth * count
    return {"element": "column", "count": count, "concrete_m3": round(vol, 4),
            "concrete_with_wastage_m3": round(vol * (1 + wastage_pct/100), 4),
            "formwork_m2": round(2*(width+depth)*height*count, 4)}

def wall(length, height, thickness, openings_m2=0.0, wastage_pct=5.0):
    area = length*height - openings_m2
    if area <= 0: raise ValueError("openings exceed wall area")
    vol = area * thickness
    return {"element": "wall", "net_area_m2": round(area, 4), "concrete_m3": round(vol, 4),
            "concrete_with_wastage_m3": round(vol * (1 + wastage_pct/100), 4),
            "formwork_m2": round(2*area, 4)}

def excavation(length, width, depth, bulking_pct=25.0):
    vol = length*width*depth
    return {"element": "excavation", "bank_volume_m3": round(vol, 4),
            "loose_volume_m3": round(vol*(1+bulking_pct/100), 4)}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, fields in [("slab", ["length","width","thickness"]),
                         ("beam", ["length","width","depth"]),
                         ("column", ["height","width","depth"]),
                         ("wall", ["length","height","thickness"]),
                         ("excavation", ["length","width","depth"])]:
        s = sub.add_parser(name)
        for f in fields: s.add_argument(f"--{f}", type=float, required=True)
        s.add_argument("--wastage-pct", type=float, default=5.0)
        if name == "column": s.add_argument("--count", type=int, default=1)
        if name == "wall": s.add_argument("--openings-m2", type=float, default=0.0)
        if name == "excavation": s.add_argument("--bulking-pct", type=float, default=25.0)
    a = p.parse_args()
    for k, v in vars(a).items():
        if isinstance(v, float) and k not in ("wastage_pct","openings_m2","bulking_pct"):
            positive(k, v)
    fn = {"slab": slab, "beam": beam, "column": column, "wall": wall, "excavation": excavation}[a.cmd]
    kw = {k: v for k, v in vars(a).items() if k != "cmd"}
    if a.cmd == "excavation": kw.pop("wastage_pct")
    print(json.dumps(fn(**kw), indent=2))

if __name__ == "__main__":
    main()
