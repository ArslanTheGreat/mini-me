"""NPC pass 4 round 06: trail speed variety"""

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


class NpcPass4Round06(unittest.TestCase):
    def test_trail_speeds(self) -> None:
        town = H.text(H.BETA / "server" / "TownFolk.luau")
        folk = town[town.index("local FOLK = {"):town.index("local function floorAt")]
        one = re.search(r'id = "walker_one".*?speed = ([0-9.]+)', folk, re.S)
        two = re.search(r'id = "walker_two".*?speed = ([0-9.]+)', folk, re.S)
        self.assertIsNotNone(one, "walker_one speed")
        self.assertIsNotNone(two, "walker_two speed")
        self.assertEqual(4.2, float(one.group(1)))
        self.assertEqual(4.9, float(two.group(1)))
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("People.walkLoop(model, loopPath, cfg.speed or 4.5)", code, path)


if __name__ == "__main__":
    unittest.main()
