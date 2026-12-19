"""NPC pass 50 round 02: the smith fallback line uses no old swing control label."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_fix, server_pair


class NpcPass50Round02(unittest.TestCase):
    def test_round02_fault(self) -> None:
        check_fix(server_pair('NpcTalk.luau'), **{
            'section': ('NpcTalk.LINES = {', 'local ROLE_ORDER'),
            'needles': ('Rush and you lose the edge.',),
            'absent': ('Swing fast', 'Swing'),
        })


if __name__ == '__main__':
    unittest.main()
