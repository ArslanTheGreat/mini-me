"""NPC pass 46 round 11: a walker stuck on stairs or a slope teleports to the far waypoint height."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round11(unittest.TestCase):
    def test_round11_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('local step = Vector3.new', 'entry.humanoid:MoveTo(target)'), 'needles': ('local snapHit = workspace:Raycast', 'snapHit.Position.Y + 3.0', 'snapHit.Normal.Y >= 0.7')})


if __name__ == "__main__":
    unittest.main()
