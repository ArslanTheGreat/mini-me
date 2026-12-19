"""World pass 11 round 9: TravelDoors portal loop ignores a non-finite or negative Heartbeat dt.

Fresh fault: elapsed, the band angle and the slow step all added the raw Heartbeat dt, so a NaN,
infinite or negative dt corrupted PortalSeconds, turned bands or stalled the brightness step.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"


class T(unittest.TestCase):
    def test_portal_loop_sanitizes_dt(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function startPortalLoop("):s.index("-- ---------------------------------------------------------------- the start")]
            guard = 'if type(dt) ~= "number" or dt ~= dt or dt == math.huge or dt == -math.huge or dt < 0 then\n\t\t\tdt = 0\n\t\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index("ticks += 1"), str(p))
            self.assertLess(block.index(guard), block.index("elapsed += dt"), str(p))
            self.assertIn("r.angle += turn * dt", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
