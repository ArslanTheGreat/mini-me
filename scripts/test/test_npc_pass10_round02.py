"""NPC pass 10 round 02: People.place refuses a home value without a finite position."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round02(unittest.TestCase):

    def test_place_reads_home_safely(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function place"):code.index("local function untrack")]
            self.assertIn("local ok, pos = pcall(function()", block, path)
            self.assertIn("return floorCF.Position or floorCF", block, path)
            self.assertIn("if not ok or pos == nil then", block, path)
            self.assertNotIn("local pos = floorCF.Position or floorCF\n", block, path)
            self.assertLess(block.index("if not ok or pos == nil then"), block.index("local fx, fy, fz"))


if __name__ == "__main__":
    unittest.main()
