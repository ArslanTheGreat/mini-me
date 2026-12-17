"""NPC pass 2 round 9: walker loops sample the whole path for floor, clearance and stander spacing."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round09(unittest.TestCase):
    def test_walk_path_is_sampled_before_start(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function pathClear", code, path)
            self.assertIn("local step = 4", code, path)
            self.assertIn("math.ceil(length / step)", code, path)
            self.assertIn("if not pathClear(loopPath, occupied) then", code, path)
            self.assertIn("farFromOccupied(sx, sz", code, path)


if __name__ == "__main__":
    unittest.main()
