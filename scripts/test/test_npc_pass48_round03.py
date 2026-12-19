"""NPC pass 48 round 03: the hint name uses the live PersonName or known town name."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_guidance


class NpcPass48Round03(unittest.TestCase):
    def test_round03_fault(self) -> None:
        check_guidance(**{
            'section': ('local function npcNameFor(model: Instance, spec: any)', 'local function npcDirFor'),
            'needles': (
                'model:GetAttribute("PersonName")',
                'return trimText(attrName)',
                'local known = if id ~= "" then NPC_NAMES[id] else nil',
                'if spec and type(spec.name) == "string" and trimText(spec.name) ~= "" then',
            ),
        })


if __name__ == '__main__':
    unittest.main()
