"""World pass 15 round 16: PhotoModeClient.show validates the saved distance enum.

Fresh fault: show assigned record.distance straight to DisplayDistanceType, so a malformed saved distance errored the restore pass instead of restoring None."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/PhotoModeClient.luau'
M = ROOT / 'projects/hidden-gems/Client/PhotoModeClient.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function show()'):s.index('local function toggle()')]
            self.assertIn('if typeof(record.distance) ~= "EnumItem" then', block, str(p))
            self.assertIn('record.distance = Enum.HumanoidDisplayDistanceType.None', block, str(p))
            self.assertIn('d.DisplayDistanceType = record.distance', block, str(p))
            self.assertLess(block.index('typeof(record.distance) ~= "EnumItem"'), block.index('d.DisplayDistanceType = record.distance'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
