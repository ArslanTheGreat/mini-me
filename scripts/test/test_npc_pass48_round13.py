"""NPC pass 48 round 13: click and touch closes clear the guidance hint for that speaker."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_fix
from scripts.test import npc_v794_helpers as H


class NpcPass48Round13(unittest.TestCase):
    def test_round13_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{
            'section': ('local function clickSpeak(player, model)', 'local function attachClick'),
            'needles': (
                'finishGuidance(player, model)',
                'finishGuidance(player, previous.who)',
            ),
        })


if __name__ == '__main__':
    unittest.main()
