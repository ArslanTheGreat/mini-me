"""NPC pass 48 round 10: advancing a step resets the old NPC hint flag."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_guidance


class NpcPass48Round10(unittest.TestCase):
    def test_round10_fault(self) -> None:
        check_guidance(**{
            'section': ('local function advance(player: Player)', 'function Guidance.talkDone(player: Player, who: any)'),
            'needles': (
                's.npcDoneKey = ""',
                'stash(player, s, true)',
                'publish(player)',
            ),
        })


if __name__ == '__main__':
    unittest.main()
