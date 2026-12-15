#!/usr/bin/env python3
"""Reinforcement bar weight, cutting length and stirrup quantities.

Unit weight uses the standard approximation d^2/162 kg/m (d in mm),
derived from steel density 7850 kg/m3.
"""
import argparse, json, math

def unit_weight_kg_m(diameter_mm):
    if diameter_mm <= 0: raise ValueError("diameter must be > 0")
    return diameter_mm**2 / 162.0

def bar(diameter_mm, length_m, count=1, wastage_pct=3.0):
    uw = unit_weight_kg_m(diameter_mm)
    total_len = length_m * count
    weight = uw * total_len
    return {"diameter_mm": diameter_mm, "unit_weight_kg_m": round(uw, 4),
            "count": count, "total_length_m": round(total_len, 3),
            "weight_kg": round(weight, 2),
            "weight_with_wastage_kg": round(weight*(1+wastage_pct/100), 2)}

def lap_length(diameter_mm, factor=40):
    """Lap length = factor x bar diameter (40d tension lap is a common default;
    always confirm against the governing code/design)."""
    return {"diameter_mm": diameter_mm, "factor": factor,
            "lap_length_mm": round(factor*diameter_mm, 1),
            "lap_length_m": round(factor*diameter_mm/1000, 3)}

def stirrups(beam_width_mm, beam_depth_mm, cover_mm, stirrup_dia_mm,
             beam_length_m, spacing_mm, hook_factor=10):
    if min(beam_width_mm, beam_depth_mm, spacing_mm) <= 0:
        raise ValueError("dimensions/spacing must be > 0")
    inner_w = beam_width_mm - 2*cover_mm
    inner_d = beam_depth_mm - 2*cover_mm
    if inner_w <= 0 or inner_d <= 0: raise ValueError("cover too large for section")
    cutting_mm = 2*(inner_w + inner_d) + 2*hook_factor*stirrup_dia_mm
    count = math.floor(beam_length_m*1000/spacing_mm) + 1
    total_m = cutting_mm/1000 * count
    return {"stirrup_cutting_length_mm": round(cutting_mm, 1), "count": count,
            "total_length_m": round(total_m, 3),
            "weight_kg": round(unit_weight_kg_m(stirrup_dia_mm)*total_m, 2)}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("bar"); b.add_argument("--diameter-mm", type=float, required=True)
    b.add_argument("--length-m", type=float, required=True); b.add_argument("--count", type=int, default=1)
    b.add_argument("--wastage-pct", type=float, default=3.0)
    l = sub.add_parser("lap"); l.add_argument("--diameter-mm", type=float, required=True)
    l.add_argument("--factor", type=float, default=40)
    s = sub.add_parser("stirrups")
    for f in ["beam-width-mm","beam-depth-mm","cover-mm","stirrup-dia-mm","beam-length-m","spacing-mm"]:
        s.add_argument(f"--{f}", type=float, required=True)
    a = p.parse_args()
    if a.cmd == "bar": out = bar(a.diameter_mm, a.length_m, a.count, a.wastage_pct)
    elif a.cmd == "lap": out = lap_length(a.diameter_mm, a.factor)
    else: out = stirrups(a.beam_width_mm, a.beam_depth_mm, a.cover_mm,
                         a.stirrup_dia_mm, a.beam_length_m, a.spacing_mm)
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
