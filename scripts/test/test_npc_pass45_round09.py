"""NPC pass 45 round 09: People.place accepts a steep wall edge hit and floats the NPC."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round09(unittest.TestCase):
    def test_round09_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('local function place', 'People.place = place'), 'needles': ('hit.Normal', 'normal.Y >= 0.7')})


if __name__ == "__main__":
    unittest.main()
