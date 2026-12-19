"""NPC pass 50 round 19: role fallback talk lines skip duplicates so the last page cannot repeat one."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_fix, server_pair


class NpcPass50Round19(unittest.TestCase):
    def test_round19_fault(self) -> None:
        check_fix(server_pair('NpcTalk.luau'), **{
            'section': ('function NpcTalk.linesFor', 'local function inTownFolk'),
            'needles': ('local seen = {}', 'if not seen[line] then', 'seen[line] = true'),
        })


if __name__ == '__main__':
    unittest.main()
