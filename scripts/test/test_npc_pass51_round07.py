"""NPC pass 51 round 07: a late fresh profile keeps the first-minute progress already earned."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_guidance


class NpcPass51Round07(unittest.TestCase):
    def test_round07_fault(self) -> None:
        check_guidance(**{
            'section': ('local function hasProgress(s): boolean', 'local function trimText(value: any): string'),
            'needles': (
                'local function hasProgress(s): boolean',
                '(tonumber(s.breaks) or 0) > 0',
                'if hasProgress(s) and type(profile) == "table" then',
                'profile.guide = snapshot(s)',
            ),
        })


if __name__ == "__main__":
    unittest.main()
