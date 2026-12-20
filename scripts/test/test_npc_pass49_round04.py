"""NPC pass 49 round 04 refreshed: first_girl names the current Deep Well pull line."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_guidance


class NpcPass49Round04(unittest.TestCase):
    def test_round04_fault(self) -> None:
        check_guidance(**{
            'section': ('local STEPS = {', 'local DAILY = {'),
            'needles': ('line = "Press Summon at the Deep Well in town.",',),
            'absent': ('Make a pull at the Deep Well in town.', 'Press Summon at the Deep Well. She fights beside you.'),
        })


if __name__ == '__main__':
    unittest.main()
