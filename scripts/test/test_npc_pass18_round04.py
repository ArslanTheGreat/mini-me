"""NPC pass 18 round 04: People.place guards the foot IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round04(unittest.TestCase):

    def test_place_foot_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function place"):code.index("local function untrack")]
            self.assertIn("local okFootPart, isFoot = pcall(function()", block, path)
            self.assertIn('return foot:IsA("BasePart")', block, path)
            self.assertIn("if foot and okFootPart and isFoot then", block, path)
            self.assertNotIn('if foot and foot:IsA("BasePart") then', block, path)


if __name__ == "__main__":
    unittest.main()
