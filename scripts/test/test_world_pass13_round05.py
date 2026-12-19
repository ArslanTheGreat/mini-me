"""World pass 13 round 5: DayCycle.start checks the hold attribute type before tonumber.

Fresh fault: start() called tonumber on the HG_HoldHour workspace attribute directly, so a table
or boolean attribute errored before the finite fallback to 8.0 could run.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "DayCycle.luau"


class T(unittest.TestCase):
    def test_start_hold_attribute_type_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function DayCycle.start()"):s.index("connection = RunService.Heartbeat")]
            self.assertIn("local rawHold = workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE)", block, str(p))
            guard = 'if type(rawHold) ~= "number" and type(rawHold) ~= "string" then\n\t\trawHold = nil\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertIn("local startHour = tonumber(rawHold) or 8.0", block, str(p))
            self.assertLess(block.index("local rawHold ="), block.index(guard), str(p))
            self.assertLess(block.index(guard), block.index("local startHour ="), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
