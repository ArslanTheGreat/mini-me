"""World pass 9 round 15: DayCycle.setHour checks finite hour before math.clamp clamps infinity to 24."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "DayCycle.luau"


class T(unittest.TestCase):
    def test_set_hour_sanitizes_before_clamp(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("function DayCycle.setHour("):s.index("function DayCycle.start()")]
            self.assertIn("local raw = tonumber(hour) or 12", body, str(p))
            self.assertIn("if raw ~= raw or raw == math.huge or raw == -math.huge then", body, str(p))
            self.assertIn("raw = 12", body, str(p))
            self.assertIn("local h = math.clamp(raw, 0, 24)", body, str(p))
            self.assertLess(body.index("if raw ~= raw"), body.index("local h = math.clamp(raw, 0, 24)"), str(p))
            self.assertNotIn("local h = math.clamp(tonumber(hour) or 12, 0, 24)", body, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
