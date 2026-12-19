"""Map audit pass 42 round 09: bridge ropes span four bays between ends and posts (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GreatTreeRoute.luau"
M = ROOT / "projects/hidden-gems/Server/GreatTreeRoute.luau"


class MapPass42Round09(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function bridge"):s.index("local function buildStops")]
            self.assertIn("local bay = span / 4", block, str(p))
            self.assertIn("for i = 0, 3 do", block, str(p))
            self.assertIn("local midBay = from + dir * (span * (i + 0.5) / 4) + off + ropeY", block, str(p))
            self.assertIn('part("Rope", CFrame.lookAt(midBay, midBay + dir), Vector3.new(0.16, 0.16, bay + 0.1)', block, str(p))
            self.assertNotIn("Vector3.new(0.16, 0.16, 4)", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
