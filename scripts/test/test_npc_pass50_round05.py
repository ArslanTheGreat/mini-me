"""NPC pass 50 round 05: a non-finite saved guide step is not treated as a real saved step."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_guidance


class NpcPass50Round05(unittest.TestCase):
    def test_round05_fault(self) -> None:
        check_guidance(**{
            'section': ('local function hasSavedGuide(profile: any): boolean', 'local function record(player: Player)'),
            'needles': (
                'profile.guide.step == profile.guide.step',
                'math.abs(profile.guide.step) ~= math.huge',
            ),
        })


if __name__ == '__main__':
    unittest.main()
