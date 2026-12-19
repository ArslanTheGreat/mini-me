"""NPC pass 17 round 14: Guidance.starterSpot guards the rock IsA checks inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round14(unittest.TestCase):

    def test_starter_spot_rock_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function starterSpot"):code.index("local function coreSpot")]
            self.assertIn("local okRockModel, isModel = pcall(function()", block, path)
            self.assertIn("local okRockPart, isPart = pcall(function()", block, path)
            self.assertIn('return rock:IsA("Model")', block, path)
            self.assertIn('return rock:IsA("BasePart")', block, path)
            self.assertIn("if rock and okRockModel and isModel then", block, path)
            self.assertIn("elseif rock and okRockPart and isPart then", block, path)


if __name__ == "__main__":
    unittest.main()
