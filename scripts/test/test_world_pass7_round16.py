"""World pass 7 round 16: UltimateCinema must reject NaN, infinite or non-positive hit seconds."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateCinema.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "UltimateCinema.luau"

class T(unittest.TestCase):
    def test_seconds_are_finite_and_bounded(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("seconds = tonumber(opts.seconds) or Cinema.SECONDS", s, str(p))
            guard = "if seconds ~= seconds or seconds == math.huge or seconds == -math.huge or seconds <= 0 or seconds > 20 then"
            self.assertIn(guard, s, str(p))
            block = s[s.index(guard):s.index(guard) + 180]
            self.assertIn("seconds = Cinema.SECONDS", block, str(p))
            self.assertIn("task.delay(seconds + 0.3, function()", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
