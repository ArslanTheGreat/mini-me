"""World pass 7 round 20: FloorPatch.start needs a started guard so repeated calls never rebuild or raze slabs."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FloorPatch.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FloorPatch.luau"

class T(unittest.TestCase):
    def test_start_is_idempotent(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local started = false", s, str(p))
            block = s[s.index("function FloorPatch.start()"):]
            guard = block.index("if started then")
            self.assertIn("return", block[guard:guard + 40], str(p))
            self.assertLess(guard, block.index('workspace:FindFirstChild("HG_FloorPatch")'), str(p))
            self.assertLess(block.index('workspace:FindFirstChild("HG_FloorPatch")'), block.index("started = true"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
