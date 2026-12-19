"""NPC pass 49 round 11: the well keeper fallback names Shards and Lumen, not Lumen alone."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_fix, server_pair


class NpcPass49Round11(unittest.TestCase):
    def test_round11_fault(self) -> None:
        check_fix(server_pair('NpcTalk.luau'), **{
            'section': ('NpcTalk.LINES = {', 'NpcTalk.DEFAULT = {'),
            'needles': (
                'well_keeper = { "The well is deep.", "The water is cold. Do not lean too far.", "Shards open the well. Lumen is its gift." },',
            ),
            'absent': ('Lumen answers those who ask.',),
        })


if __name__ == '__main__':
    unittest.main()
