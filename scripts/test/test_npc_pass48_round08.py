"""NPC pass 48 round 08: a talk with the wrong NPC does not clear another hint."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_guidance


class NpcPass48Round08(unittest.TestCase):
    def test_round08_fault(self) -> None:
        check_guidance(**{
            'section': ('function Guidance.talkDone(player: Player, who: any)', 'function Guidance.accept'),
            'needles': (
                'if not spec or not npcMatches(who, spec) then',
                'return false',
                'if s.npcDoneKey == step.key then',
            ),
            'absent': ('FieldGuide', 'GuideHud'),
        })


if __name__ == '__main__':
    unittest.main()
