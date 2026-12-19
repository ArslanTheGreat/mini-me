"""NPC pass 49 round 12: the shopkeeper fallback names Shards and Glimmer, not ore and cores."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_fix, server_pair


class NpcPass49Round12(unittest.TestCase):
    def test_round12_fault(self) -> None:
        check_fix(server_pair('NpcTalk.luau'), **{
            'section': ('NpcTalk.LINES = {', 'NpcTalk.DEFAULT = {'),
            'needles': (
                'shopkeeper = { "Good gear costs good Shards.", "Bring Glimmer and we will talk.", "Shards first. Then the good gear." },',
            ),
            'absent': ('Good ore buys good gear.', 'Bring me a core and we will talk.'),
        })


if __name__ == '__main__':
    unittest.main()
