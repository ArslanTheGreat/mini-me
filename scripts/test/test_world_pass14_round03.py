"""SprintBar.MAX_SECONDS sanitizes stored config value.

Fresh fault: MAX_SECONDS read SprintStamina.CONFIG.sprintSeconds straight away, so a missing config or a non-finite value made math.clamp fail in the bar update.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/SprintBar.luau'
M = ROOT / 'projects/hidden-gems/Client/SprintBar.luau'


class T(unittest.TestCase):
    def test_max_seconds_is_finite(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local CONFIG = SprintBar.CONFIG'):s.index('local gui = Instance.new')]
            self.assertIn('local RAW_SECONDS = if type(SprintStamina.CONFIG) == "table" then SprintStamina.CONFIG.sprintSeconds else nil', block, str(p))
            self.assertIn('local MAX_SECONDS = if type(RAW_SECONDS) == "number" and RAW_SECONDS == RAW_SECONDS and RAW_SECONDS ~= math.huge and RAW_SECONDS ~= -math.huge and RAW_SECONDS > 0 then RAW_SECONDS else 8.0', block, str(p))
            self.assertLess(block.index('local RAW_SECONDS'), block.index('local MAX_SECONDS'), str(p))
            self.assertLess(block.index('local RAW_SECONDS'), block.index('else 8.0'), str(p))
            self.assertNotIn('local MAX_SECONDS = SprintStamina.CONFIG.sprintSeconds', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
