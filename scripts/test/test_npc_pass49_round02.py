"""NPC pass 49 round 02: take_core names the live Take core prompt, not TAKE."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_guidance


class NpcPass49Round02(unittest.TestCase):
    def test_round02_fault(self) -> None:
        check_guidance(**{
            'section': ('local STEPS = {', 'local DAILY = {'),
            'needles': ('line = "Tap Take core on the floating core.",',),
            'absent': ('Tap TAKE on the floating core.',),
        })


if __name__ == '__main__':
    unittest.main()
