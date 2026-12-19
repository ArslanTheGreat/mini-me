"""NPC pass 19 round 09: NpcTalk.inTownFolk guards the parent Name and Parent reads inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round09(unittest.TestCase):

    def test_in_town_folk_parent_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function inTownFolk"):code.index("local function isPerson")]
            self.assertIn("local okHere, start = pcall(function()", block, path)
            self.assertIn("local okParent, name, nextParent = pcall(function()", block, path)
            self.assertIn("return parent.Name, parent.Parent", block, path)
            self.assertNotIn("local parent = model.Parent", block, path)
            self.assertNotIn('if parent.Name == "TownFolk" then', block, path)


if __name__ == "__main__":
    unittest.main()
