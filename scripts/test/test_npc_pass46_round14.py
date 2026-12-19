"""NPC pass 46 round 14: a crowded plaza runs out of fallback seats before the outer ring."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round14(unittest.TestCase):
    def test_round14_fault(self) -> None:
        check_fix((H.BETA / 'server/TownFolk.luau', H.MAP / 'Server/TownFolk.luau'), **{'section': ('local function findSpot', 'local MAX_PATH_SAMPLES'), 'needles': ('{ 22.5, 0 }', '{ 25, 0 }', '{ 27.5, 0 }', '{ 30, 0 }', '{ -30, -30 }')})


if __name__ == "__main__":
    unittest.main()
