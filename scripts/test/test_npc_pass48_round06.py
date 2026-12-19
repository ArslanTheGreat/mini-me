"""NPC pass 48 round 06: a missing NPC clears the hint and target, and the chain end clears all."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_guidance


class NpcPass48Round06(unittest.TestCase):
    def test_round06_fault(self) -> None:
        check_guidance(**{
            'section': ('local function publish(player: Player)', 'local function canAccept'),
            'needles': (
                'local npcInfo = npcInfoFor(player, npcSpec)',
                'setIf(player, "Q_NpcTarget", nil)',
                'setIf(player, "Q_NpcHint", "")',
                'setIf(player, "Q_NpcActive", false)',
                'setIf(player, "Q_NpcId", "")',
                'setIf(player, "Q_NpcDone", false)',
            ),
        })


if __name__ == '__main__':
    unittest.main()
