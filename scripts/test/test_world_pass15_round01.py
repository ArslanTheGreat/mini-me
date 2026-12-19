"""World pass 15 round 1: DayCycle start heartbeat guards HG_HoldHour type before tonumber.

Fresh fault: the heartbeat passed the raw HG_HoldHour workspace attribute to tonumber, so a table or boolean attribute errored every tick instead of ignoring the hold."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/DayCycle.luau'
M = ROOT / 'projects/hidden-gems/Server/DayCycle.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("function DayCycle.start()"):s.index("function DayCycle.stop()")]
            self.assertIn('local rawHeld = workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE)', body, str(p))
            self.assertIn('if type(rawHeld) ~= "number" and type(rawHeld) ~= "string" then', body, str(p))
            self.assertIn('rawHeld = nil', body, str(p))
            self.assertIn('local held = tonumber(rawHeld)', body, str(p))
            self.assertLess(body.index('type(rawHeld) ~= "number"'), body.index('local held = tonumber(rawHeld)'), str(p))
            self.assertNotIn('local held = tonumber(workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE))', body, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
