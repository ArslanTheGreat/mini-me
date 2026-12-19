"""NPC pass 45 round 11: People walkers block players and each other on the path."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round11(unittest.TestCase):
    def test_round11_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'needles': ('WALKER_GROUP = "HGNPCWalker"', 'PLAYER_GROUP = "HGPlayer"', 'CollisionGroupSetCollidable(WALKER_GROUP, PLAYER_GROUP, false)', 'd.CollisionGroup = WALKER_GROUP', 'd.CollisionGroup = PLAYER_GROUP')})


if __name__ == "__main__":
    unittest.main()
