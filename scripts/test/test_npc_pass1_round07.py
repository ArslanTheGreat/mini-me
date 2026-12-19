"""NPC pass 1 round 7: de-bunched town positions, each stander faces path or landmark."""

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


class NpcPass1Round07(unittest.TestCase):
    def test_folk_are_debunched_and_faced(self) -> None:
        town = H.text(H.BETA / "server" / "TownFolk.luau")
        folk = town[town.index("local FOLK = {"):town.index("local function floorAt")]
        rows = re.findall(r'id = "([^"]+)".*?x = (\d+),\s*z = (\d+),.*?look = Vector3\.new\((\d+), 0, (\d+)\)', folk, re.S)
        self.assertEqual(9, len(rows), rows)
        spots = {}
        for ident, x, z, fx, fz in rows:
            if ident in ("walker_one", "walker_two"):
                continue
            spots[ident] = (int(x), int(z))
            self.assertNotEqual((int(x), int(z)), (int(fx), int(fz)), ident)
        self.assertEqual(7, len(spots))
        for a in spots:
            for b in spots:
                if a < b:
                    d = math.dist(spots[a], spots[b])
                    self.assertGreaterEqual(d, 10.0, f"{a} and {b} are {d:.1f} studs apart")
        self.assertEqual({
            "shopkeeper": (4232, 791), "queue_one": (4198, 792), "queue_two": (4208, 798),
            "well_keeper": (4180, 768), "smith": (4170, 785), "sweeper": (4176, 798),
            "sitter": (4218, 786),
        }, spots)
        # Walker loops stay at least 10 studs from every stander's spot.
        for ident in ("walker_one", "walker_two"):
            block = re.search(rf'id = "{ident}".*?loop = \{{(.*?)\}}', folk, re.S)
            self.assertIsNotNone(block, ident)
            pts = [(int(px), int(pz)) for px, pz in re.findall(r"Vector3\.new\((\d+), 0, (\d+)\)", block.group(1))]
            self.assertGreaterEqual(len(pts), 4, ident)
            for p in pts:
                for name, spot in spots.items():
                    self.assertGreaterEqual(math.dist(p, spot), 10.0, f"{ident} loop point {p} too close to {name}")


if __name__ == "__main__":
    unittest.main()
