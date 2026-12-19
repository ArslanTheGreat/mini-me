"""NPC pass 48 round 15: manual close, death and respawn clear the guidance hint."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_fix
from scripts.test import npc_v794_helpers as H


class NpcPass48Round15(unittest.TestCase):
    def test_round15_fault(self) -> None:
        pair = (H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau')
        check_fix(pair, **{
            'section': ('local function resetPlayerTalk(player)', 'local function closeLostSpeakers'),
            'needles': ('finishGuidance(player, previous.who)',),
        })
        check_fix(pair, **{
            'section': ('if action == "closed" then', 'if okConnect then'),
            'needles': ('finishGuidance(player, previous.who)',),
        })


if __name__ == '__main__':
    unittest.main()
