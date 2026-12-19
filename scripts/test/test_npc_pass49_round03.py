"""NPC pass 49 round 03: cut_core names the live Cut core prompt, not CUT."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_guidance


class NpcPass49Round03(unittest.TestCase):
    def test_round03_fault(self) -> None:
        check_guidance(**{
            'section': ('local STEPS = {', 'local DAILY = {'),
            'needles': ('line = "Hold Cut core at the town bench.",',),
            'absent': ('Hold CUT at the town bench.',),
        })


if __name__ == '__main__':
    unittest.main()
