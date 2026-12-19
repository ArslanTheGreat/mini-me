"""Map audit pass 42 round 13: windlass crank meets the drum end (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass42Round13(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function windlass"):s.index("local function scaffold")]
            self.assertIn('part("Windlass crank", cf * CFrame.new(2.0, 3.1, 0)', block, str(p))
            self.assertNotIn('part("Windlass crank", cf * CFrame.new(1.72, 3.1, 0)', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
