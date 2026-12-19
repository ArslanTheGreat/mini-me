"""NPC pass 48 round 16: opening a talk clears any stale return timer before holding."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_fix
from scripts.test import npc_v794_helpers as H


class NpcPass48Round16(unittest.TestCase):
    def test_round16_fault(self) -> None:
        pair = (H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau')
        check_fix(pair, **{
            'section': ('local function clickSpeak(player, model)', 'local function attachClick'),
            'needles': ('model:SetAttribute("HG_TalkReturn", nil)',),
        })
        check_fix(pair, **{
            'section': ('prompt.Triggered:Connect(function(player)', 'local orphans = {}'),
            'needles': ('model:SetAttribute("HG_TalkReturn", nil)',),
        })


if __name__ == '__main__':
    unittest.main()
