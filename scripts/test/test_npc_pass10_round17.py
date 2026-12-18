"""NPC pass 10 round 17: Guidance.blankState sanitizes the starting Shards attribute."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round17(unittest.TestCase):

    def test_blank_state_last_dust(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function blankState"):code.index("local function stepIndex")]
            self.assertIn("local startDust = player:GetAttribute(DUST_ATTR)", block, path)
            self.assertIn('if type(startDust) ~= "number" or startDust ~= startDust or math.abs(startDust) == math.huge then', block, path)
            self.assertIn("startDust = 0", block, path)
            self.assertIn("lastDust = startDust,", block, path)
            self.assertNotIn("lastDust = player:GetAttribute(DUST_ATTR) or 0,", block, path)


if __name__ == "__main__":
    unittest.main()
