"""Map audit pass 42 round 05: ivy hanging ends attach to the strip bottoms (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticShapes.luau"
M = ROOT / "projects/hidden-gems/Server/RusticShapes.luau"


class MapPass42Round05(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function ivy"):s.index("-- soft wide slabs")]
            self.assertIn("for i = 1, strips do", block, str(p))
            self.assertIn("local stripBottom = top - len", block, str(p))
            self.assertIn("CFrame.new(pos.X, stripBottom - 0.55, pos.Z)", block, str(p))
            self.assertNotIn("pos.Y - h * 0.42 - 0.5", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
