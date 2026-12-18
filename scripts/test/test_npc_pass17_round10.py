"""NPC pass 17 round 10: NpcTalk.start guards the child prompt IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round10(unittest.TestCase):

    def test_start_child_prompt_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("for _, child in ipairs(children) do"):code.index("if not prompt then")]
            self.assertIn("local okChild, isChild = pcall(function()", block, path)
            self.assertIn('return child:IsA("ProximityPrompt")', block, path)
            self.assertIn("if okChild and isChild then", block, path)
            self.assertNotIn('if prompt == nil and child:IsA("ProximityPrompt") then', block, path)


if __name__ == "__main__":
    unittest.main()
