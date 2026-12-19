"""Map audit pass 45 round 20: claim and collect pads stood 1.1 studs above the ground (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Claim.luau"
M = ROOT / "projects/hidden-gems/Server/Claim.luau"


class MapPass45Round20(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('part(model, "Claim pad", Vector3.new(8, 1.2, 5), base + Vector3.new(0, 0.5, -half - 3)', s, str(p))
            self.assertNotIn('part(model, "Collect pad", Vector3.new(4, 1.2, 3), base + Vector3.new(6.0, 0.5, -half - 3)', s, str(p))
            self.assertIn('part(model, "Claim pad", Vector3.new(8, 0.4, 5), base + Vector3.new(0, 0.2, -half - 3)', s, str(p))
            self.assertIn('part(model, "Collect pad", Vector3.new(4, 0.4, 3), base + Vector3.new(6.0, 0.2, -half - 3)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
