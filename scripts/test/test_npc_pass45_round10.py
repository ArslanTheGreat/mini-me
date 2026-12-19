"""NPC pass 45 round 10: People walkers have all parts non-colliding and fall through the floor."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round10(unittest.TestCase):
    def test_round10_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('function People.walkLoop', 'local function animateIdle'), 'needles': ('if d.Name == "Left Leg" or d.Name == "Right Leg" then', 'd.CanCollide = true')})


if __name__ == "__main__":
    unittest.main()
