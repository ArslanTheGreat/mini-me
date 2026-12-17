"""NPC pass 1 round 4: Deep Well card girls use R6 classic clothes, no gem weld."""

from __future__ import annotations

import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round04(unittest.TestCase):
    def test_deepwell_girls_have_no_welded_gem(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            src = H.text(path)
            self.assertRegex(src, r"local GIRL_LOOK = \{(?:.|\n)*?miner = \{ shirtId = 23784268, pantsId = 6185594263 \}(?:.|\n)*?fighter = \{ shirtId = 6714776044, pantsId = 4128128295 \}")
            girl = H.code_only(src[src.index("local function buildGirl"):src.index("DeepWell.girls = {}")])
            for gone in ("Weld", "WeldConstraint", "Gem", "UpperTorso", 'Instance.new("Part")'):
                self.assertNotIn(gone, girl, gone)
            self.assertIn("shirtId = look.shirtId", girl)
            self.assertIn("pantsId = look.pantsId", girl)
            self.assertIn('model.Name = "Girl_" .. girl.id', girl)
        self.assertEqual(
            H.text(H.BETA / "server" / "DeepWell.luau"),
            H.text(H.MAP / "Server" / "DeepWell.luau"),
            "DeepWell BETA and map copy must match",
        )


if __name__ == "__main__":
    unittest.main()
