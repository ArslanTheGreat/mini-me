"""NPC pass 15 round 09: People.turnBody reads home LookVector inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round09(unittest.TestCase):

    def test_turnbody_home_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function turnBody"):code.index("local function nearWalker")]
            self.assertIn("local okLook, look = pcall(function()", block, path)
            self.assertIn("return entry.home.LookVector", block, path)
            self.assertIn("if not okLook then", block, path)
            self.assertNotIn("local look = entry.home.LookVector", block, path)


if __name__ == "__main__":
    unittest.main()
