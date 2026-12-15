"""Unit tests with hand-checked expected values. Run: python3 -m unittest discover tests"""
import json, subprocess, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def run(script, *args, stdin=None):
    r = subprocess.run([sys.executable, str(ROOT / script), *args],
                       capture_output=True, text=True, input=stdin)
    assert r.returncode == 0, r.stderr
    return r.stdout

def run_json(script, *args, stdin=None):
    return json.loads(run(script, *args, stdin=stdin))

class TestTakeoff(unittest.TestCase):
    def test_slab(self):  # 6x4x0.15 = 3.6 m3; +5% = 3.78
        out = run_json("skills/quantity-takeoff/scripts/takeoff.py",
                       "slab", "--length", "6", "--width", "4", "--thickness", "0.15")
        self.assertEqual(out["concrete_m3"], 3.6)
        self.assertEqual(out["concrete_with_wastage_m3"], 3.78)
        self.assertEqual(out["formwork_m2"], 27.0)  # 24 + 2*10*0.15

    def test_column(self):  # 3.5*0.3*0.3*8 = 2.52 m3
        out = run_json("skills/quantity-takeoff/scripts/takeoff.py",
                       "column", "--height", "3.5", "--width", "0.3", "--depth", "0.3", "--count", "8")
        self.assertEqual(out["concrete_m3"], 2.52)

class TestConcrete(unittest.TestCase):
    def test_m20_one_m3_no_wastage(self):
        # dry = 1.54; cement = 1.54/5.5 = 0.28 m3 -> 403.2 kg -> 8.06 bags
        out = run_json("skills/concrete-calculator/scripts/concrete.py",
                       "--volume-m3", "1", "--grade", "M20", "--wastage-pct", "0")
        self.assertAlmostEqual(out["cement_kg"], 403.2, places=1)
        self.assertAlmostEqual(out["cement_bags"], 8.06, places=2)
        self.assertAlmostEqual(out["sand_m3"], 0.42, places=4)
        self.assertAlmostEqual(out["aggregate_m3"], 0.84, places=4)

class TestRebar(unittest.TestCase):
    def test_unit_weight(self):  # T16: 256/162 = 1.5802 kg/m
        out = run_json("skills/rebar-calculator/scripts/rebar.py",
                       "bar", "--diameter-mm", "16", "--length-m", "1")
        self.assertAlmostEqual(out["unit_weight_kg_m"], 1.5802, places=4)

    def test_stirrups(self):
        # inner 220x520, cutting = 2*(220+520)+2*10*10 = 1680 mm
        # count = floor(6000/150)+1 = 41
        out = run_json("skills/rebar-calculator/scripts/rebar.py", "stirrups",
                       "--beam-width-mm", "300", "--beam-depth-mm", "600", "--cover-mm", "40",
                       "--stirrup-dia-mm", "10", "--beam-length-m", "6", "--spacing-mm", "150")
        self.assertEqual(out["stirrup_cutting_length_mm"], 1680)
        self.assertEqual(out["count"], 41)

    def test_lap(self):
        out = run_json("skills/rebar-calculator/scripts/rebar.py",
                       "lap", "--diameter-mm", "20", "--factor", "40")
        self.assertEqual(out["lap_length_mm"], 800)

class TestMasonry(unittest.TestCase):
    def test_tiles(self):  # 24 m2 / 0.36 = 66.67, +10% = 73.3 -> 74 tiles, 19 boxes of 4
        out = run_json("skills/masonry-finishes/scripts/masonry.py", "tiles",
                       "--area-m2", "24", "--tiles-per-box", "4")
        self.assertEqual(out["tiles"], 74)
        self.assertEqual(out["boxes"], 19)

    def test_bricks_positive(self):
        out = run_json("skills/masonry-finishes/scripts/masonry.py", "bricks",
                       "--wall-length-m", "5", "--wall-height-m", "3", "--wall-thickness-m", "0.215")
        self.assertGreater(out["bricks"], 1000)
        self.assertGreater(out["mortar_dry_m3"], out["mortar_wet_m3"])

class TestBoq(unittest.TestCase):
    def test_totals(self):
        items = json.dumps([{"description": "Concrete", "unit": "m3", "quantity": 10, "rate": 350},
                            {"description": "Rebar", "unit": "kg", "quantity": 500, "rate": 4}])
        out = run_json("skills/boq-generator/scripts/boq.py", "--format", "json",
                       "--contingency-pct", "10", stdin=items)
        self.assertEqual(out["subtotal"], 5500)       # 3500 + 2000
        self.assertEqual(out["grand_total"], 6050)    # +10% contingency

class TestDocuments(unittest.TestCase):
    def test_site_diary(self):
        out = run("skills/site-diary/scripts/site_diary.py",
                  stdin=json.dumps({"date": "2026-12-15", "manpower": {"workers": 24, "site_agent": 1},
                                    "work_done": ["Cast slab B2"]}))
        self.assertIn("Site Diary — 2026-12-15", out)
        self.assertIn("Total: 25", out)

    def test_rfi(self):
        out = run("skills/rfi-method-statement/scripts/documents.py", "rfi",
                  stdin=json.dumps({"subject": "Beam depth", "question": "Confirm depth?"}))
        self.assertIn("Request for Information", out)
        self.assertIn("Confirm depth?", out)

class TestUnits(unittest.TestCase):
    def test_mpa_psi(self):  # 1 MPa = 145.038 psi
        out = run_json("skills/unit-conversion-check/scripts/units.py", "convert",
                       "--value", "1", "--from", "MPa", "--to", "psi")
        self.assertAlmostEqual(out["result"], 145.038, places=2)

    def test_dimension_mismatch_refused(self):
        r = subprocess.run([sys.executable,
                            str(ROOT / "skills/unit-conversion-check/scripts/units.py"),
                            "convert", "--value", "1", "--from", "m3", "--to", "kg"],
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("dimension mismatch", r.stderr)

if __name__ == "__main__":
    unittest.main()
