"""NPC pass 49 round 13: Sedge names the live Summon prompt, not pull."""

from __future__ import annotations

import re
import unittest

from scripts.test.npc_pass49_helpers import H, both_text, server_pair


class NpcPass49Round13(unittest.TestCase):
    def test_round13_fault(self) -> None:
        pair = server_pair('TownFolk.luau')
        town = both_text(pair)
        folk = town[town.index('local FOLK = {'):town.index('local function floorAt')]
        block = re.search(r'id = "well_keeper".*?lines = \{(.*?)\},', folk, re.S)
        self.assertIsNotNone(block)
        lines = re.findall(r'"([^"]+)"', block.group(1))
        self.assertEqual(3, len(lines))
        self.assertEqual(len(lines), len(set(lines)))
        self.assertIn('One Summon is all it takes to wake them.', lines)
        self.assertNotIn('One pull is all it takes to wake them.', lines)
        for line in lines:
            self.assertLessEqual(len(line), 46)


if __name__ == '__main__':
    unittest.main()
