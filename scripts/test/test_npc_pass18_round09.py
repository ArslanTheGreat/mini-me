"""NPC pass 18 round 09: People.turnBody reads the root Position inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round09(unittest.TestCase):

    def test_turn_body_position_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function turnBody"):code.index("local function nearWalker")]
            self.assertIn("local okHere, here = pcall(function()", block, path)
            self.assertIn("return root.Position", block, path)
            self.assertIn("if not okHere or not here or not finite(here.X)", block, path)
            self.assertNotIn("local here = root.Position", block, path)


if __name__ == "__main__":
    unittest.main()
