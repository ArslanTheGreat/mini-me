"""NPC pass 15 round 04: People.walkLoop guards the model IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round04(unittest.TestCase):

    def test_walkloop_model_isa(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function People.walkLoop"):code.index("local function animateIdle")]
            self.assertIn("local okModel, isModel = pcall(function()", block, path)
            self.assertIn("return model:IsA(\"Model\")", block, path)
            self.assertIn("if not okModel or not isModel then", block, path)
            self.assertNotIn('if not model or not model:IsA("Model") then', block, path)


if __name__ == "__main__":
    unittest.main()
