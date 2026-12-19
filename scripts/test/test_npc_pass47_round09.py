"""NPC pass 47 round 09: NPC keeps facing a nearby player after the talk closes instead of home facing."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round09(unittest.TestCase):
    def test_round09_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'needles': ('GetAttribute("HG_TalkReturn")', 'entry.returning = returning', 'not entry.returning')})


if __name__ == '__main__':
    unittest.main()
