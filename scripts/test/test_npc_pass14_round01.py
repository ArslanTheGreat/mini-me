"""NPC pass 14 round 01: People.place reads floorCF.LookVector inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round01(unittest.TestCase):

    def test_place_look_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function place"):code.index("local function untrack")]
            self.assertIn("local okLook, look = pcall(function()", block, path)
            self.assertIn("return floorCF.LookVector", block, path)
            self.assertIn("if not okLook then", block, path)
            self.assertIn("look = nil", block, path)
            self.assertNotIn("local look = floorCF.LookVector", block, path)


if __name__ == "__main__":
    unittest.main()
