"""NPC pass 12 round 12: TalkBox.giveWalkBack ignores a non-finite saved walk speed"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round12(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function giveWalkBack"):code.index("function TalkBox.hide")]
            self.assertIn('if type(savedWalk) == "number" and savedWalk == savedWalk and math.abs(savedWalk) ~= math.huge', block, path)
            self.assertIn("and savedHumanoid and savedHumanoid == hum and hum.Parent then", block, path)


if __name__ == "__main__":
    unittest.main()
