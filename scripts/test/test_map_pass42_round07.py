"""Map audit pass 42 round 07: deck side handrails run along Z (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GreatTreeRoute.luau"
M = ROOT / "projects/hidden-gems/Server/GreatTreeRoute.luau"


class MapPass42Round07(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function deck"):s.index("-- a flight of steps from (x0,y0)")]
            self.assertIn('{ cx - w / 2, cz, d, 0.3, "z" }', block, str(p))
            self.assertIn('{ cx + w / 2, cz, d, 0.3, "z" }', block, str(p))
            self.assertIn('local railSize = if e[5] == "x" then Vector3.new(len, 0.22, 0.22) else Vector3.new(0.22, 0.22, len)', block, str(p))
            self.assertIn('part("Handrail", CFrame.new(e[1], cy + 3.6, e[2]), railSize', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
