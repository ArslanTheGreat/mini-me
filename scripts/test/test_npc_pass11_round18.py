"""NPC pass 11 round 18: Guidance.blankState clamps a negative starting Shards value."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round18(unittest.TestCase):

    def test_blank_state_negative_dust(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function blankState"):code.index("local function stepIndex")]
            self.assertIn("if startDust < 0 then", block, path)
            self.assertIn("startDust = 0", block, path)
            self.assertLess(block.index("if startDust < 0 then"), block.index("lastDust = startDust,"), path)


if __name__ == "__main__":
    unittest.main()
