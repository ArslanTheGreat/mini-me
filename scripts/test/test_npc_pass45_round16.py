"""NPC pass 45 round 16: TownFolk aborts the whole town build when a stationary findSpot errors."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round16(unittest.TestCase):
    def test_round16_fault(self) -> None:
        check_fix((H.BETA / 'server/TownFolk.luau', H.MAP / 'Server/TownFolk.luau'), **{'section': ('function TownFolk.start', 'local humans = 0'), 'needles': ('local okStationSpot, sx, sz = pcall(function()', 'if not okStationSpot then')})


if __name__ == "__main__":
    unittest.main()
