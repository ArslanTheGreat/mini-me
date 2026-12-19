"""Map audit pass 42 round 18: slate stack starts on the ground and slabs touch (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass42Round18(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function slateStack"):s.index("local function lanternStand")]
            self.assertIn("CFrame.new((i % 2) * 0.12, 0.05 + (i - 1) * 0.1, 0)", block, str(p))
            self.assertNotIn("CFrame.new((i % 2) * 0.12, i * 0.12, 0)", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
