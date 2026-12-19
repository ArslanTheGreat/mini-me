"""NPC pass 49 round 04: first_girl names the live Summon prompt, not pull."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass49_helpers import check_guidance


class NpcPass49Round04(unittest.TestCase):
    def test_round04_fault(self) -> None:
        check_guidance(**{
            'section': ('local STEPS = {', 'local DAILY = {'),
            'needles': ('line = "Press Summon at the Deep Well. She fights beside you.",',),
            'absent': ('Stand at the Deep Well and pull.',),
        })
        map_text = H.text(H.MAP / "Server" / "Guidance.luau")
        self.assertIn(
            'step.line = "Stand at the Deep Well in the Tide Vault and press Summon. She fights beside you."',
            map_text,
        )
        self.assertNotIn('and pull. She fights beside you.', map_text)


if __name__ == '__main__':
    unittest.main()
