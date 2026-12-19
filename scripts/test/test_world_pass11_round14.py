"""World pass 11 round 14: DayCycle heartbeat ignores a non-finite or negative clock step.

Fresh fault: dt = now - t0 went straight into accrued, so a bad clock reading could subtract from
the day cycle, stall it forever or poison accrued with NaN.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "DayCycle.luau"


class T(unittest.TestCase):
    def test_heartbeat_sanitizes_dt(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("connection = RunService.Heartbeat:Connect"):s.index("print(string.format(\"[Day] cycle started:")]
            guard = 'if type(dt) ~= "number" or dt ~= dt or dt == math.huge or dt == -math.huge or dt < 0 then\n\t\t\tdt = 0\n\t\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index("local dt = now - t0"), block.index(guard), str(p))
            self.assertLess(block.index(guard), block.index("accrued += dt"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
