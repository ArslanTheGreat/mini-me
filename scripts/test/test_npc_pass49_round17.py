"""NPC pass 49 round 17: opening a talk publishes the real page count for the conversation."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_fix, client_pair


class NpcPass49Round17(unittest.TestCase):
    def test_round17_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('function TalkBox.say(name, lines)', 'build()\nplace()'),
            'needles': (
                'local pages = math.max(1, math.ceil((#shown + #moreLines) / MAX_LINES))',
                'box:SetAttribute("TalkPages", pages)',
                'box:SetAttribute("TalkPage", 1)',
                'pageStart = 1',
            ),
        })


if __name__ == '__main__':
    unittest.main()
