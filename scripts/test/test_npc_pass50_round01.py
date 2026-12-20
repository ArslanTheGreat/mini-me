"""NPC pass 50 round 01 refreshed: first_girl now names the Deep Well pull line in both copies."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_guidance


class NpcPass50Round01(unittest.TestCase):
    def test_round01_fault(self) -> None:
        check_guidance(**{
            'section': ('local STEPS = {', 'local NPC_HINTS = {'),
            'needles': ('title = "VISIT THE DEEP WELL"', 'Press Summon at the Deep Well in town.'),
            'absent': ('SUMMON YOUR FIRST GIRL', 'title = "PULL', 'Make a pull at the Deep Well in town.'),
        })


if __name__ == '__main__':
    unittest.main()
