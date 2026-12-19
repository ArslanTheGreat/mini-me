"""NPC pass 48 round 12: NpcTalk safely calls Guidance.talkDone when a talk finishes."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_fix
from scripts.test import npc_v794_helpers as H


class NpcPass48Round12(unittest.TestCase):
    def test_round12_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{
            'section': ('local function finishGuidance(player, model)', 'local function clickSpeak'),
            'needles': (
                'return require(script.Parent:WaitForChild("Guidance", 2))',
                'type(Guidance.talkDone) == "function"',
                'Guidance.talkDone(player, model)',
            ),
        })


if __name__ == '__main__':
    unittest.main()
