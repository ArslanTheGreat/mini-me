"""NPC pass 49 round 07: an empty saved guide table migrates instead of resetting to step 1."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_guidance


class NpcPass49Round07(unittest.TestCase):
    def test_round07_fault(self) -> None:
        check_guidance(**{
            'section': ('local function hasSavedGuide', 'local function trimText(value: any): string'),
            'needles': (
                'return type(profile) == "table" and type(profile.guide) == "table" and type(profile.guide.step) == "number"',
                'if hasSavedGuide(profile) then',
                'restore(player, profile.guide)',
                'local kind = legacyKind(profile)',
                'profile.guide = snapshot(s)',
            ),
        })


if __name__ == '__main__':
    unittest.main()
