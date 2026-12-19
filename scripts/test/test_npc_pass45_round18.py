"""NPC pass 45 round 18: DeepWell girls spawn floating over missing floor tiles."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round18(unittest.TestCase):
    def test_round18_fault(self) -> None:
        check_fix((H.BETA / 'server/DeepWell.luau', H.MAP / 'Server/DeepWell.luau'), **{'section': ('local function spawnGirls', 'function DeepWell.pulse'), 'needles': ('local okFloor, girlFloor = pcall(function()', 'Vector3.new(spot.X, spot.Y + 20, spot.Z)', 'spot = Vector3.new(spot.X, girlFloor, spot.Z)', 'normal.Y >= 0.7')})


if __name__ == "__main__":
    unittest.main()
