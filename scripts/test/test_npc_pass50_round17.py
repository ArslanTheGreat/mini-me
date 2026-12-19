"""NPC pass 50 round 17: the client scan cap matches the 24-line server paging cap."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_fix, client_pair


class NpcPass50Round17(unittest.TestCase):
    def test_round17_fault(self) -> None:
        pair = client_pair('TalkBox.luau')
        check_fix(pair, **{
            'section': ('local MAX_LINES = 3', 'local function short('),
            'needles': ('local MAX_TOTAL_LINES = 24',),
        })
        check_fix(pair, **{
            'section': ('function TalkBox.say(name, lines)', 'build()\nplace()'),
            'needles': (
                'local scan = math.min(#lines, MAX_SCAN)',
                'scan = math.min(scan, MAX_TOTAL_LINES)',
            ),
        })


if __name__ == '__main__':
    unittest.main()
