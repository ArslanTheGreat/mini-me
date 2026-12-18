"""NPC pass 19 round 08: NpcTalk.nameFor reads the humanoid DisplayName inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round08(unittest.TestCase):

    def test_name_for_display_name_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function nameFor"):code.index("local function lastLineFor")]
            self.assertIn("local okDisplay, displayName = pcall(function()", block, path)
            self.assertIn("return humanoid and humanoid.DisplayName or \"\"", block, path)
            self.assertIn("if not okDisplay then", block, path)
            self.assertNotIn("local displayName = humanoid and humanoid.DisplayName or \"\"", block, path)


if __name__ == "__main__":
    unittest.main()
