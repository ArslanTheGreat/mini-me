"""NPC pass 17 round 17: Guidance.attach guards the child IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round17(unittest.TestCase):

    def test_attach_child_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function attach"):code.index("local function bodyOf")]
            self.assertIn("local okChild, isChild = pcall(function()", block, path)
            self.assertIn('return child:IsA("ProximityPrompt")', block, path)
            self.assertIn("if okChild and isChild and prompt == nil then", block, path)
            self.assertNotIn('if child:IsA("ProximityPrompt") and prompt == nil then', block, path)


if __name__ == "__main__":
    unittest.main()
