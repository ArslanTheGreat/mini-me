"""NPC pass 48 round 20: a second talk resets the page and keeps the walk stopped."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_fix
from scripts.test import npc_v794_helpers as H


class NpcPass48Round20(unittest.TestCase):
    def test_round20_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{
            'section': ('function TalkBox.say(name, lines)', 'build()\nplace()'),
            'needles': (
                'box:SetAttribute("TalkPage", 1)',
                'pageStart = 1',
            ),
            'absent': ('giveWalkBack()',),
        })


if __name__ == '__main__':
    unittest.main()
