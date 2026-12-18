"""NPC pass 19 round 04: People.turnBody guards the root Parent read inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round04(unittest.TestCase):

    def test_turn_body_root_parent_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function turnBody"):code.index("local function nearWalker")]
            self.assertIn("local okParent, alive = pcall(function()", block, path)
            self.assertIn("return root.Parent", block, path)
            self.assertIn("if not okParent or not alive then", block, path)
            self.assertNotIn("if not root or not root.Parent then", block, path)


if __name__ == "__main__":
    unittest.main()
