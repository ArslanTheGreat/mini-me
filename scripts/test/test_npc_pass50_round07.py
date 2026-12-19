"""NPC pass 50 round 07: the guidance retry cooldown clears after the profile loads."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import H


class NpcPass50Round07(unittest.TestCase):
    def test_round07_fault(self) -> None:
        for path in (H.BETA / 'server/Guidance.luau', H.MAP / 'Server/Guidance.luau'):
            code = H.code_only(H.text(path))
            block = code[code.index('local function record(player: Player)'):code.index('local function trimText(value: any): string')]
            self.assertGreaterEqual(block.count('retryAt[player] = nil'), 3, path)
            self.assertIn('loaded[player] = true\n\t\tretryAt[player] = nil', block.replace('\r', ''), path)


if __name__ == '__main__':
    unittest.main()
