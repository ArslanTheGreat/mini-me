"""Map audit pass 40 round 19: DayCycle.colourClose normalises bad tolerance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/DayCycle.luau"
M = ROOT / "projects/hidden-gems/Server/DayCycle.luau"


class MapPass40Round19(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function colourClose'):s.index('local function signatureOf', s.index('local function colourClose'))]
            self.assertIn('if type(t) ~= "number" or t ~= t or math.abs(t) == math.huge or t < 0 then\n\t\tt = 0.01\n\tend', block, str(p))
            self.assertLess(block.index('if type(t) ~= "number" or t ~= t or math.abs(t) == math.huge or t < 0 then\n\t\tt = 0.01\n\tend'), block.index('return math.abs(a.R - b.R) <= t'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
