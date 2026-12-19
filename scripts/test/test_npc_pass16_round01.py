"""NPC pass 16 round 01: People.sit guards the model IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round01(unittest.TestCase):

    def test_sit_model_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function People.sit"):code.index("local function waypointOk")]
            self.assertIn("local okModel, isModel = pcall(function()", block, path)
            self.assertIn('return model:IsA("Model")', block, path)
            self.assertIn("if not okModel or not isModel then", block, path)


if __name__ == "__main__":
    unittest.main()
