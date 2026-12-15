#!/usr/bin/env python3
"""Concrete volume and nominal-mix material quantities (SI units).

Nominal mix ratios (cement:sand:coarse aggregate by volume), e.g. M20 = 1:1.5:3.
Dry-volume factor 1.54 accounts for voids/shrinkage from wet to dry volume.
"""
import argparse, json

GRADES = {"M5": (1,5,10), "M7.5": (1,4,8), "M10": (1,3,6), "M15": (1,2,4),
          "M20": (1,1.5,3), "M25": (1,1,2)}
CEMENT_DENSITY = 1440.0   # kg/m3
SAND_DENSITY = 1600.0     # kg/m3 (dry loose, typical)
AGG_DENSITY = 1550.0      # kg/m3 (dry loose, typical)

def materials(volume_m3, grade="M20", wastage_pct=5.0, wc_ratio=0.5, bag_kg=50.0, dry_factor=1.54):
    if volume_m3 <= 0: raise ValueError("volume must be > 0")
    if grade not in GRADES: raise ValueError(f"grade must be one of {sorted(GRADES)}")
    wet = volume_m3 * (1 + wastage_pct/100)
    dry = wet * dry_factor
    c, s, a = GRADES[grade]
    total = c + s + a
    cement_m3, sand_m3, agg_m3 = dry*c/total, dry*s/total, dry*a/total
    cement_kg = cement_m3 * CEMENT_DENSITY
    return {"grade": grade, "mix_ratio": f"{c}:{s}:{a}",
            "wet_volume_m3": round(wet, 4), "dry_volume_m3": round(dry, 4),
            "cement_kg": round(cement_kg, 2), "cement_bags": round(cement_kg/bag_kg, 2),
            "sand_m3": round(sand_m3, 4), "sand_kg": round(sand_m3*SAND_DENSITY, 2),
            "aggregate_m3": round(agg_m3, 4), "aggregate_kg": round(agg_m3*AGG_DENSITY, 2),
            "water_litres": round(cement_kg*wc_ratio, 2), "wc_ratio": wc_ratio}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--volume-m3", type=float, required=True)
    p.add_argument("--grade", default="M20")
    p.add_argument("--wastage-pct", type=float, default=5.0)
    p.add_argument("--wc-ratio", type=float, default=0.5)
    p.add_argument("--bag-kg", type=float, default=50.0)
    a = p.parse_args()
    print(json.dumps(materials(a.volume_m3, a.grade, a.wastage_pct, a.wc_ratio, a.bag_kg), indent=2))

if __name__ == "__main__":
    main()
