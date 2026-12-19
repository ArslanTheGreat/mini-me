"""NPC pass 48 round 07: finishing the named talk clears that step's hint."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_guidance


class NpcPass48Round07(unittest.TestCase):
    def test_round07_fault(self) -> None:
        check_guidance(**{
            'section': ('function Guidance.talkDone(player: Player, who: any)', 'function Guidance.accept'),
            'needles': (
                'local step = STEPS[s.step]',
                'local spec = NPC_HINTS[step.key]',
                'if not spec or not npcMatches(who, spec) then',
                's.npcDoneKey = step.key',
                'stash(player, s, true)',
                'publish(player)',
            ),
        })


if __name__ == '__main__':
    unittest.main()
