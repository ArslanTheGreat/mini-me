"""NPC pass 19 round 10: NpcTalk.isPerson guards the DeepWellGirls parent reads inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round10(unittest.TestCase):

    def test_is_person_girls_parent_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function isPerson"):code.index("local function titleName")]
            self.assertIn("local okStart, start = pcall(function()", block, path)
            self.assertIn("local okParent, isGirls, nextParent = pcall(function()", block, path)
            self.assertIn('return parent.Name == "DeepWellGirls", parent.Parent', block, path)
            self.assertIn("if isGirls then", block, path)
            self.assertNotIn('if parent.Name == "DeepWellGirls" then', block, path)


if __name__ == "__main__":
    unittest.main()
