"""NPC pass 50 round 09: a corrupt MAX_TOTAL above 24 clamps back to the paging cap."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_fix, server_pair


class NpcPass50Round09(unittest.TestCase):
    def test_round09_fault(self) -> None:
        check_fix(server_pair('NpcTalk.luau'), **{
            'section': ('function NpcTalk.start()', 'local remote = ReplicatedStorage'),
            'needles': (
                'NpcTalk.MAX_TOTAL > 24',
                'NpcTalk.MAX_TOTAL = 24',
                'NpcTalk.MAX_TOTAL = math.floor(NpcTalk.MAX_TOTAL)',
            ),
        })


if __name__ == '__main__':
    unittest.main()
