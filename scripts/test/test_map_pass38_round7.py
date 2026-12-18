"""Map audit pass 38 round 7: Chibi.animate guards bad seed."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/Chibi.luau"
M = ROOT / "projects/hidden-gems/Shared/Chibi.luau"


class MapPass38Round7(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('local seedValue = if type(seed) == "number" and seed == seed and math.abs(seed) ~= math.huge then seed else 0\n\tlocal phase = seedValue * 0.7', s, str(p))
            self.assertLess(s.index('local seedValue = if type(seed) == "number" and seed == seed and math.abs(seed) ~= math.huge then seed else 0\n\tlocal phase = seedValue * 0.7'), s.rindex('local t0 = os.clock()'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
