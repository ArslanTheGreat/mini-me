"""NPC pass 3 round 12: player spawn is reserved against town placement"""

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


class NpcPass3Round12(unittest.TestCase):
    def test_spawn_reserved_in_occupied(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local occupied = { { x = 4000, z = 812 } }", code, path)
            self.assertIn("local MIN_SPOT = 10", code, path)
        town = H.text(H.BETA / "server" / "TownFolk.luau")
        folk = town[town.index("local FOLK = {"):town.index("local function floorAt")]
        rows = re.findall(r'id = "([^"]+)".*?x = (\d+),\s*z = (\d+),.*?loop = \{(.*?)\}', folk, re.S)
        self.assertEqual(2, len(rows))
        for ident, x, z, loop in rows:
            pts = [(int(x), int(z))] + [(int(px), int(pz)) for px, pz in re.findall(r"Vector3\.new\((\d+), 0, (\d+)\)", loop)]
            for p in pts:
                self.assertGreaterEqual(math.dist(p, (4000, 812)), 10.0, f"{ident} at {p} too close to spawn")


if __name__ == "__main__":
    unittest.main()
