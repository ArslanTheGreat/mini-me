"""NPC pass 49 round 19: closing on the final page clears the page attributes."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_fix, client_pair


class NpcPass49Round19(unittest.TestCase):
    def test_round19_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('function TalkBox.hide()', 'local function build()'),
            'needles': (
                'box:SetAttribute("TalkPage", 0)',
                'box:SetAttribute("TalkPages", 0)',
                'moreLines = {}',
                'pageStart = 1',
            ),
        })


if __name__ == '__main__':
    unittest.main()
