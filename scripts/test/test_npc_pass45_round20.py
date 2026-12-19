"""NPC pass 45 round 20: DeepWell girls attach to nil when the girls folder fails to build."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round20(unittest.TestCase):
    def test_round20_fault(self) -> None:
        check_fix((H.BETA / 'server/DeepWell.luau', H.MAP / 'Server/DeepWell.luau'), **{'section': ('local function spawnGirls', 'local spots ='), 'flat': ('if not folder then return end',)})


if __name__ == "__main__":
    unittest.main()
