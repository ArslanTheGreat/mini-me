"""NPC pass 48 round 04: the hint direction is measured from the player's facing."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_guidance


class NpcPass48Round04(unittest.TestCase):
    def test_round04_fault(self) -> None:
        check_guidance(**{
            'section': ('local function npcDirFor(player: Player, target: Vector3)', 'local function npcInfoFor'),
            'needles': (
                'local cf = root.CFrame',
                'local look, right = cf.LookVector, cf.RightVector',
                'return if ahead >= 0 then "AHEAD" else "BEHIND"',
                'return if side >= 0 then "RIGHT" else "LEFT"',
            ),
        })


if __name__ == '__main__':
    unittest.main()
