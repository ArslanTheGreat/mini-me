"""NPC pass 45 round 13: People stuck recovery teleports a walker 2.6 studs above the floor."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round13(unittest.TestCase):
    def test_round13_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('local step = Vector3.new', 'entry.humanoid:MoveTo(target)'), 'needles': ('local step = Vector3.new(here.X + flatUnit.X * 4, target.Y, here.Z + flatUnit.Z * 4)',), 'absent': ('target.Y + 2.6',)})


if __name__ == "__main__":
    unittest.main()
