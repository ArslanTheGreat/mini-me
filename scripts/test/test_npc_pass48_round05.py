"""NPC pass 48 round 05: the named hint reads the resolved name and the step place."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_guidance


class NpcPass48Round05(unittest.TestCase):
    def test_round05_fault(self) -> None:
        check_guidance(**{
            'section': ('local function npcHintFor(spec: any, info: any)', 'local function npcMatches'),
            'needles': (
                'local where = if spec and type(spec.where) == "string" and spec.where ~= "" then spec.where else "TOWN"',
                'return "Talk to " .. info.name .. " at " .. where .. "."',
            ),
        })


if __name__ == '__main__':
    unittest.main()
