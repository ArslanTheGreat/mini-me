"""NPC pass 51 round 01: taking a core before its step still counts for take_core later."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import H, check_guidance


class NpcPass51Round01(unittest.TestCase):
    def test_round01_fault(self) -> None:
        check_guidance(**{
            'section': ('function Guidance.coreTaken(player: Player)', 'function Guidance.coreCut(player: Player)'),
            'needles': ('s.taken += 1', 'stash(player, s, true)', 'return false'),
        })
        for path in (H.BETA / 'server/Guidance.luau', H.MAP / 'Server/Guidance.luau'):
            code = H.code_only(H.text(path))
            block = code[code.index('function Guidance.coreTaken'):code.index('function Guidance.coreCut')]
            guard = block.index('if not step or step.key ~= "take_core" then')
            self.assertLess(block.index('s.taken += 1'), guard, path)
            self.assertLess(block.index('stash(player, s, true)'), guard, path)


if __name__ == "__main__":
    unittest.main()
