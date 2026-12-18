"""Map audit pass 37 round 12: Chibi.measure rejects bad scale."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/Chibi.luau"
M = ROOT / "projects/hidden-gems/Shared/Chibi.luau"


class MapPass37Round12(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('local s = if type(scale) == "number" and scale == scale and math.abs(scale) ~= math.huge and scale > 0 then scale else 1', s, str(p))
            self.assertLess(s.index('local s = if type(scale) == "number" and scale == scale and math.abs(scale) ~= math.huge and scale > 0 then scale else 1'), s.index('local headSize = Chibi.HEAD * s'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
