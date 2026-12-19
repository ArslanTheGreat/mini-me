"""NPC pass 12 round 17: Guidance.boardPad validates board and post positions"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round17(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function boardPad"):code.index("local function buildGivers")]
            self.assertIn("local bpos = board.Position", block, path)
            self.assertIn("local postY = ppos and ppos.Y", block, path)
            self.assertIn("local sizeY = psize and psize.Y", block, path)
            self.assertIn("local padZ = bpos.Z + 4.4", block, path)
            self.assertIn("pad.Position = Vector3.new(bpos.X, y, padZ)", block, path)


if __name__ == "__main__":
    unittest.main()
