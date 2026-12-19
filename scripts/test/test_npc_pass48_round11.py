"""NPC pass 48 round 11: the cleared NPC hint survives a save round trip."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_guidance


class NpcPass48Round11(unittest.TestCase):
    def test_round11_fault(self) -> None:
        check_guidance(**{
            'section': ('local function snapshot(s): any', 'local function finiteNumber'),
            'needles': (
                'npcDoneKey = if type(s.npcDoneKey) == "string" then s.npcDoneKey else ""',
            ),
        })
        check_guidance(**{
            'section': ('local function restore(player: Player, saved: any)', 'local function legacyKind'),
            'needles': (
                'if type(saved.npcDoneKey) == "string" then',
                's.npcDoneKey = saved.npcDoneKey',
            ),
        })


if __name__ == '__main__':
    unittest.main()
