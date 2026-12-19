"""NPC pass 51 round 03: guidance state keeps a per-step talked table in blank state and snapshots."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_guidance


class NpcPass51Round03(unittest.TestCase):
    def test_round03_fault(self) -> None:
        check_guidance(**{
            'section': ('local function blankState(player: Player)', 'local function stepIndex(key: string)'),
            'needles': ('npcDoneKey = "",', 'talked = {},'),
        })
        check_guidance(**{
            'section': ('local function snapshot(s): any', 'local function finiteNumber'),
            'needles': (
                'local talked = {}',
                'if type(s.talked) == "table" then',
                'if done == true and type(key) == "string" and stepIndex(key) <= #STEPS then',
                'talked[key] = true',
                'talked = talked,',
            ),
        })


if __name__ == "__main__":
    unittest.main()
