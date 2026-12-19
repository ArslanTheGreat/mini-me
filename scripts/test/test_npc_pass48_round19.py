"""NPC pass 48 round 19: a talk refused over a panel sends closed and never shows the box."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass48_helpers import check_fix


class NpcPass48Round19(unittest.TestCase):
    def test_round19_fault(self) -> None:
        pair = (H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau')
        check_fix(pair, **{
            'section': ('local function closeServerTalk()', 'function TalkBox.say'),
            'needles': ('remote:FireServer("closed")',),
        })
        check_fix(pair, **{
            'section': ('function TalkBox.say(name, lines)', 'build()\nplace()'),
            'needles': (
                'blockedByPanel ~= nil and blockedByPanel()',
                'closeServerTalk()',
                'quietClose = true',
            ),
        })
        code = H.code_only(H.text(pair[0]))
        block = code[code.index('function TalkBox.say(name, lines)'):code.index('build()\nplace()')]
        self.assertLess(block.index('blockedByPanel'), block.index('shown = {}'))


if __name__ == '__main__':
    unittest.main()
