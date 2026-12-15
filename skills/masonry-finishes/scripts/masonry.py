#!/usr/bin/env python3
"""Brickwork, plaster and tiling quantities (SI units)."""
import argparse, json, math

def bricks(wall_length_m, wall_height_m, wall_thickness_m, openings_m2=0.0,
           brick_l_mm=215, brick_h_mm=65, brick_w_mm=102.5, joint_mm=10, wastage_pct=5.0):
    area = wall_length_m*wall_height_m - openings_m2
    if area <= 0: raise ValueError("openings exceed wall area")
    wall_vol = area * wall_thickness_m
    brick_vol = brick_l_mm*brick_h_mm*brick_w_mm/1e9
    with_joint = (brick_l_mm+joint_mm)*(brick_h_mm+joint_mm)*(brick_w_mm+joint_mm)/1e9
    count = wall_vol / with_joint
    mortar_wet = wall_vol - count*brick_vol
    mortar_dry = mortar_wet * 1.30  # dry-volume factor for mortar
    return {"net_wall_area_m2": round(area, 4), "wall_volume_m3": round(wall_vol, 4),
            "bricks": math.ceil(count), "bricks_with_wastage": math.ceil(count*(1+wastage_pct/100)),
            "mortar_wet_m3": round(mortar_wet, 4), "mortar_dry_m3": round(mortar_dry, 4)}

def plaster(area_m2, thickness_mm=12, ratio_cement=1, ratio_sand=4, wastage_pct=5.0):
    if area_m2 <= 0: raise ValueError("area must be > 0")
    wet = area_m2 * thickness_mm/1000 * (1 + wastage_pct/100)
    dry = wet * 1.30
    total = ratio_cement + ratio_sand
    cement_kg = dry * ratio_cement/total * 1440
    return {"area_m2": area_m2, "thickness_mm": thickness_mm, "mix": f"{ratio_cement}:{ratio_sand}",
            "mortar_dry_m3": round(dry, 4), "cement_kg": round(cement_kg, 2),
            "cement_bags_50kg": round(cement_kg/50, 2),
            "sand_m3": round(dry*ratio_sand/total, 4)}

def tiles(area_m2, tile_l_mm=600, tile_w_mm=600, wastage_pct=10.0, tiles_per_box=None):
    if area_m2 <= 0: raise ValueError("area must be > 0")
    tile_area = tile_l_mm*tile_w_mm/1e6
    count = area_m2/tile_area * (1 + wastage_pct/100)
    out = {"area_m2": area_m2, "tile_area_m2": round(tile_area, 4),
           "tiles": math.ceil(count)}
    if tiles_per_box: out["boxes"] = math.ceil(out["tiles"]/tiles_per_box)
    return out

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("bricks")
    for f in ["wall-length-m","wall-height-m","wall-thickness-m"]:
        b.add_argument(f"--{f}", type=float, required=True)
    b.add_argument("--openings-m2", type=float, default=0.0)
    b.add_argument("--wastage-pct", type=float, default=5.0)
    pl = sub.add_parser("plaster"); pl.add_argument("--area-m2", type=float, required=True)
    pl.add_argument("--thickness-mm", type=float, default=12)
    t = sub.add_parser("tiles"); t.add_argument("--area-m2", type=float, required=True)
    t.add_argument("--tile-l-mm", type=float, default=600); t.add_argument("--tile-w-mm", type=float, default=600)
    t.add_argument("--wastage-pct", type=float, default=10.0); t.add_argument("--tiles-per-box", type=int)
    a = p.parse_args()
    if a.cmd == "bricks": out = bricks(a.wall_length_m, a.wall_height_m, a.wall_thickness_m, a.openings_m2, wastage_pct=a.wastage_pct)
    elif a.cmd == "plaster": out = plaster(a.area_m2, a.thickness_mm)
    else: out = tiles(a.area_m2, a.tile_l_mm, a.tile_w_mm, a.wastage_pct, a.tiles_per_box)
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
