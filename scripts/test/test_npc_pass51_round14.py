"""NPC pass 51 round 14: the watch loop checks clearance against the real guide panel and fitted box."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_fix, client_pair


class NpcPass51Round14(unittest.TestCase):
    def test_round14_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('local function watch()', 'remote = ReplicatedStorage:WaitForChild'),
            'needles': (
                'local okGuide, card = pcall(function()',
                'return HudLayout.guidePanel(vp)',
                'guide = card',
                'return fitTalkBox(vp, mine)',
                'mine = fitted',
            ),
        })


if __name__ == "__main__":
    unittest.main()
