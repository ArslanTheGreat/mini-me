"""NPC pass 15 round 12: TownFolk.clearAt reads part fields inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round12(unittest.TestCase):

    def test_clearat_fields_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function clearAt"):code.index("local doors:")]
            self.assertIn("local okFields, tr, collide = pcall(function()", block, path)
            self.assertIn("return part.Transparency, part.CanCollide", block, path)
            self.assertIn("if not okFields then", block, path)
            self.assertIn("if collide or type(tr) ~= \"number\"", block, path)


if __name__ == "__main__":
    unittest.main()
