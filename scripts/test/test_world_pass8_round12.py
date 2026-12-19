"""World pass 8 round 12: DayCycle rejects NaN and infinite hours in preset, setHour and start."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "DayCycle.luau"


class T(unittest.TestCase):
    def test_non_finite_hours_fall_back(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            preset = s[s.index("function DayCycle.preset("):s.index("local a, b, t")]
            self.assertIn("local h = tonumber(hour) or 0", preset, str(p))
            self.assertIn("if h ~= h or h == math.huge or h == -math.huge then", preset, str(p))
            self.assertIn("h = 0", preset, str(p))
            self.assertIn("h = h % 24", preset, str(p))
            self.assertNotIn("local h = ((hour or 0) % 24)", preset, str(p))
            setter = s[s.index("function DayCycle.setHour("):s.index("function DayCycle.start()")]
            self.assertIn("if h ~= h or h == math.huge or h == -math.huge then", setter, str(p))
            self.assertIn("h = 12", setter, str(p))
            starter = s[s.index("function DayCycle.start()"):s.index("local written = 1")]
            self.assertIn("if startHour ~= startHour or startHour == math.huge or startHour == -math.huge then", starter, str(p))
            self.assertIn("startHour = 8.0", starter, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
