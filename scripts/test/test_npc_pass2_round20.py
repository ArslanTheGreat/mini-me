"""NPC pass 2 round 20: walker_two loop starts at its first point and stays clear of the player spawn."""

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


class NpcPass2Round20(unittest.TestCase):
    def test_walker_two_loop_clear_of_spawn(self) -> None:
        spawn = (4000, 812)
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            town = H.text(path)
            folk = town[town.index("local FOLK = {"):town.index("local function floorAt")]
            block = re.search(r'id = "walker_two".*?x = (\d+),\s*z = (\d+),.*?loop = \{(.*?)\}', folk, re.S)
            self.assertIsNotNone(block, path)
            x, z = int(block.group(1)), int(block.group(2))
            pts = [(int(px), int(pz)) for px, pz in re.findall(r"Vector3\.new\((\d+), 0, (\d+)\)", block.group(3))]
            self.assertEqual(4, len(pts), path)
            self.assertEqual((x, z), pts[0], "walker_two start must match first loop point")
            for p in pts:
                self.assertGreaterEqual(math.dist(p, spawn), 10.0, f"walker_two point {p} too close to spawn {spawn}")
            # pass 1 spacing promise kept against every stander
            for sid, sx, sz in re.findall(r'id = "([^"]+)".*?x = (\d+),\s*z = (\d+),', folk, re.S):
                if sid in ("walker_one", "walker_two"):
                    continue
                for p in pts:
                    self.assertGreaterEqual(math.dist(p, (int(sx), int(sz))), 10.0, f"walker_two point {p} too close to {sid}")


if __name__ == "__main__":
    unittest.main()
