"""NPC pass 51 round 04: a saved talk memory survives restore and rejects unknown step keys."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_guidance


class NpcPass51Round04(unittest.TestCase):
    def test_round04_fault(self) -> None:
        check_guidance(**{
            'section': ('local function restore(player: Player, saved: any)', 'local function legacyKind'),
            'needles': (
                'if type(saved.talked) == "table" then',
                'if done == true and type(key) == "string" and stepIndex(key) <= #STEPS then',
                's.talked[key] = true',
            ),
        })


if __name__ == "__main__":
    unittest.main()
