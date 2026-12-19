"""NPC pass 48 round 09: talk completion matches the live person even when the card is hidden."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_guidance


class NpcPass48Round09(unittest.TestCase):
    def test_round09_fault(self) -> None:
        check_guidance(**{
            'section': ('local function npcMatches(who: any, spec: any)', 'local function seamSpot'),
            'needles': (
                'local id = normalizeNpcId(who)',
                'if id == spec.id then',
                'return type(spec.model) == "string" and id == string.lower(spec.model)',
            ),
            'absent': ('FieldGuide', 'GuideHud'),
        })


if __name__ == '__main__':
    unittest.main()
