"""NPC pass 45 round 14: TownFolk floorAt accepts a steep wall edge and floats the NPC."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round14(unittest.TestCase):
    def test_round14_fault(self) -> None:
        check_fix((H.BETA / 'server/TownFolk.luau', H.MAP / 'Server/TownFolk.luau'), **{'section': ('local function floorAt', 'local function clearAt'), 'needles': ('hit.Normal', 'ny < 0.7')})


if __name__ == "__main__":
    unittest.main()
