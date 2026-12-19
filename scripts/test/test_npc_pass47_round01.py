"""NPC pass 47 round 01: talk prompt remembers the player who opened it."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round01(unittest.TestCase):
    def test_round01_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'section': ('prompt.Triggered:Connect(function(player)', 'dressed += 1'), 'needles': ('model:SetAttribute("HG_TalkUserId", player.UserId)', 'player.UserId')})


if __name__ == '__main__':
    unittest.main()
