"""NPC pass 51 round 06: publish clears the hint for a remembered talk only once the step is accepted."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_guidance


class NpcPass51Round06(unittest.TestCase):
    def test_round06_fault(self) -> None:
        check_guidance(**{
            'section': ('local function publish(player: Player)', 'local function canAccept'),
            'needles': (
                'local heard = s.accepted and type(s.talked) == "table" and s.talked[step.key] == true',
                'local npcDone = (type(s.npcDoneKey) == "string" and s.npcDoneKey == step.key) or heard',
            ),
        })


if __name__ == "__main__":
    unittest.main()
