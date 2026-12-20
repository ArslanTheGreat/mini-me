"""NPC pass 49 round 01: first_seam names the live Mine prompt, not Swing."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_guidance


class NpcPass49Round01(unittest.TestCase):
    def test_round01_fault(self) -> None:
        check_guidance(**{
            'section': ('local STEPS = {', 'local DAILY = {'),
            'needles': ('line = "Mine the glowing rock three times.",',),
            'absent': ('Swing the glowing rock three times.',),
        })


if __name__ == '__main__':
    unittest.main()
