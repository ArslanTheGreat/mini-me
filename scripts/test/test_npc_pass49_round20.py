"""NPC pass 49 round 20: Deep Well girl cards use the live Roster trades, not old MINER/FIGHTER roles."""

from __future__ import annotations

import re
import unittest

from scripts.test.npc_pass49_helpers import H, both_text, server_pair


class NpcPass49Round20(unittest.TestCase):
    def test_round20_fault(self) -> None:
        pair = server_pair('DeepWell.luau')
        src = both_text(pair)
        block = src[src.index('DeepWell.GIRLS = {'):src.index('local STORE')]
        self.assertIn('role = "CUTTER"', block)
        self.assertIn('role = "GUARD"', block)
        self.assertNotIn('role = "MINER"', block)
        self.assertNotIn('role = "FIGHTER"', block)
        miner = block[block.index('id = "miner"'):block.index('id = "fighter"')]
        fighter = block[block.index('id = "fighter"'):]
        self.assertRegex(miner, r'(?s)name = "Mica Vale".*?role = "CUTTER"')
        self.assertRegex(fighter, r'(?s)name = "Pippa Posy".*?role = "GUARD"')
        roster = H.text(H.BETA / "shared" / "Roster.luau")
        self.assertRegex(roster, r'"mica", "Mica Vale", "Verdant", "Rough", "cutter"')
        self.assertRegex(roster, r'"pippa", "Pippa Posy", "Radiant", "Polished", "guard"')


if __name__ == '__main__':
    unittest.main()
