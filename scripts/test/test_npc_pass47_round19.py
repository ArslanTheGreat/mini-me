"""NPC pass 47 round 19: home-only DeepWell girl turns to nearby players and stops facing the portal."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round19(unittest.TestCase):
    def test_round19_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'needles': ('GetAttribute("HG_HomeOnly")', 'homeOnly = homeOnly', 'not entry.homeOnly')})


if __name__ == '__main__':
    unittest.main()
