"""NPC pass 46 round 13: a blocked walker near a doorway, stall or the well teleports through the blocker."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round13(unittest.TestCase):
    def test_round13_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('local step = Vector3.new', 'entry.humanoid:MoveTo(target)'), 'needles': ('local blockedAhead = false', 'aheadHit = workspace:Raycast', 'if okAhead and aheadHit then', 'if not blockedAhead then')})


if __name__ == "__main__":
    unittest.main()
