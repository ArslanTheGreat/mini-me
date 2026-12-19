"""NPC pass 50 round 03: a fresh Save profile that answers mid-step keeps the step progress."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_guidance


class NpcPass50Round03(unittest.TestCase):
    def test_round03_fault(self) -> None:
        check_guidance(**{
            'section': ('local function record(player: Player)', 'local function trimText(value: any): string'),
            'needles': (
                'local migrated = blankState(player)',
                'migrate(migrated, kind)',
                'profile.guide = snapshot(migrated)',
                's = migrated',
            ),
        })


if __name__ == '__main__':
    unittest.main()
