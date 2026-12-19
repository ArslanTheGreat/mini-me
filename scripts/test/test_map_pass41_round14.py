"""Map audit pass 41 round 14: RusticFinish dome bands meet with no vertical gap."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticFinish.luau"
M = ROOT / "projects/hidden-gems/Server/RusticFinish.luau"


class MapPass41Round14(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function cap(pos, radius, s)"):s.index("function Finish.domes()")]
            self.assertIn("local y = pos.Y + (i - 1) * (radius * 0.3)", block, str(p))
            self.assertGreaterEqual(block.count("radius * 0.3"), 3, str(p))
            self.assertNotIn("radius * 0.34", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
