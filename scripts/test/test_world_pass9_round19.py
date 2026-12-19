"""World pass 9 round 19: DayCycle Heartbeat ignores a non-finite HG_HoldHour number."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "DayCycle.luau"


class T(unittest.TestCase):
    def test_heartbeat_ignores_non_finite_held_hour(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("function DayCycle.start()"):s.index("function DayCycle.stop()")]
            # World pass 15 round 1, source commit e5e2f3d0: the heartbeat now checks the
            # HG_HoldHour type before tonumber.
            self.assertIn("local rawHeld = workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE)", body, str(p))
            self.assertIn('if type(rawHeld) ~= "number" and type(rawHeld) ~= "string" then', body, str(p))
            self.assertIn("local held = tonumber(rawHeld)", body, str(p))
            self.assertIn("if held and held == held and math.abs(held) ~= math.huge then", body, str(p))
            self.assertLess(body.index("if held and held == held"), body.index("DayCycle.apply(held, false)"), str(p))
            self.assertNotIn("if held then\n\t\t\tif DayCycle.apply(held, false)", body, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
