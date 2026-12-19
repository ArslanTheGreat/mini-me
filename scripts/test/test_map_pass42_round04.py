"""Map audit pass 42 round 04: flower stem starts at the ground (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticShapes.luau"
M = ROOT / "projects/hidden-gems/Server/RusticShapes.luau"


class MapPass42Round04(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function flower"):s.index("-- a broken strip down the wall")]
            self.assertIn('part("Stem", CFrame.new(pos.X, pos.Y + 0.55, pos.Z), Vector3.new(0.12, 1.1, 0.12)', block, str(p))
            self.assertNotIn('part("Stem", CFrame.new(pos.X, pos.Y + 0.4, pos.Z)', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
