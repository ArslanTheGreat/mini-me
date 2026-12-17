"""NPC pass 3 round 02: unique classic outfits across town and Deep Well"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass3Round02(unittest.TestCase):
    def test_all_people_have_unique_outfits(self) -> None:
        town = H.text(H.BETA / "server" / "TownFolk.luau")
        folk = town[town.index("local FOLK = {"):town.index("local function floorAt")]
        folk_rows = re.findall(r'id = "([^"]+)".*?shirtId = (\d+),\s*pantsId = (\d+),', folk, re.S)
        self.assertEqual(9, len(folk_rows), folk_rows)
        dw = H.text(H.BETA / "server" / "DeepWell.luau")
        look = dw[dw.index("local GIRL_LOOK = {"):dw.index("local function buildGirl")]
        girl_rows = re.findall(r'(\w+) = \{ shirtId = (\d+), pantsId = (\d+) \}', look)
        self.assertEqual(2, len(girl_rows), girl_rows)
        pairs = [(int(s), int(p)) for _, s, p in folk_rows + girl_rows]
        self.assertEqual(len(pairs), len(set(pairs)), "every person needs a unique classic outfit: " + repr(pairs))
        self.assertTrue({s for s, _ in pairs} <= H.SHIRTS)
        self.assertTrue({p for _, p in pairs} <= H.PANTS)
        self.assertEqual(H.text(H.BETA / "server" / "TownFolk.luau"), H.text(H.MAP / "Server" / "TownFolk.luau"))
        self.assertEqual(H.text(H.BETA / "server" / "DeepWell.luau"), H.text(H.MAP / "Server" / "DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
