"""NPC pass 45 round 17: TownFolk fallback ring skips NPCs in a crowded plaza."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round17(unittest.TestCase):
    def test_round17_fault(self) -> None:
        check_fix((H.BETA / 'server/TownFolk.luau', H.MAP / 'Server/TownFolk.luau'), **{'section': ('local function findSpot', 'for _, off in ipairs(ring)'), 'needles': ('{ 17.5, 0 }', '{ 20, 0 }', '{ -20, -20 }')})


if __name__ == "__main__":
    unittest.main()
