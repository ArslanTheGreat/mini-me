"""NPC pass 50 round 01: the first girl step title says Summon, not the old pull control."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import H, check_guidance


class NpcPass50Round01(unittest.TestCase):
    def test_round01_fault(self) -> None:
        check_guidance(**{
            'section': ('local STEPS = {', 'local NPC_HINTS = {'),
            'needles': ('title = "SUMMON YOUR FIRST GIRL"', 'Press Summon at the Deep Well'),
            'absent': ('PULL YOUR FIRST GIRL', 'title = "PULL'),
        })
        code = H.code_only(H.text(H.MAP / 'Server/Guidance.luau'))
        block = code[code.index('if IS_LM then'):code.index('local state = {}')]
        self.assertIn('step.title = "GO DOWN TO THE SUNKEN SHRINE"', block)
        self.assertIn('step.line = "Follow the violet beam through the Tide Vault and down the shaft."', block)
        self.assertIn('Stand at the Deep Well in the Tide Vault and press Summon.', block)
        self.assertNotIn('PULL', block)
        self.assertNotIn('pull', block)


if __name__ == '__main__':
    unittest.main()
