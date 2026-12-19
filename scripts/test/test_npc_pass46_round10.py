"""NPC pass 46 round 10: the walker collision group leaves the talk click host outside the default query group."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round10(unittest.TestCase):
    def test_round10_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'section': ('local function attachClick', 'function NpcTalk.start'), 'needles': ('host.CanQuery = true', 'host.CollisionGroup = "Default"')})


if __name__ == "__main__":
    unittest.main()
