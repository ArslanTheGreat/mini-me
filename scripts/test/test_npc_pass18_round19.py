"""NPC pass 18 round 19: TalkBox.giveWalkBack guards the humanoid Parent and WalkSpeed write inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round19(unittest.TestCase):

    def test_give_walk_back_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function giveWalkBack"):code.index("function TalkBox.hide")]
            self.assertIn("local okParent, alive = pcall(function()", block, path)
            self.assertIn("return hum.Parent", block, path)
            self.assertIn("if okParent and alive then", block, path)
            self.assertIn("pcall(function()\n\t\t\t\thum.WalkSpeed = savedWalk\n\t\t\tend)", block, path)
            self.assertIn("and savedHumanoid and savedHumanoid == hum then", block, path)
            self.assertNotIn("and savedHumanoid == hum and hum.Parent then", block, path)


if __name__ == "__main__":
    unittest.main()
