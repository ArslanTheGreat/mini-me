"""NPC pass 46 round 15: the doorway clearance is too narrow for wide doors and lets walkers clip the frame."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round15(unittest.TestCase):
    def test_round15_fault(self) -> None:
        check_fix((H.BETA / 'server/TownFolk.luau', H.MAP / 'Server/TownFolk.luau'), **{'section': ('local function clearOfDoors', 'local MIN_SPOT'), 'needles': ('local bodyClear = math.max(5.5, span * 0.5 + 3.0)', 'clear = bodyClear', 'math.max(20.25, clear * clear)')})


if __name__ == "__main__":
    unittest.main()
