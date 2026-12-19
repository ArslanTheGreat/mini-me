"""NPC pass 51 round 02: cutting a core before its step still counts for cut_core later."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import H, check_guidance


class NpcPass51Round02(unittest.TestCase):
    def test_round02_fault(self) -> None:
        check_guidance(**{
            'section': ('function Guidance.coreCut(player: Player)', 'function Guidance.creatureDown(player: Player)'),
            'needles': ('s.cut += 1', 'stash(player, s, true)', 'return false'),
        })
        for path in (H.BETA / 'server/Guidance.luau', H.MAP / 'Server/Guidance.luau'):
            code = H.code_only(H.text(path))
            block = code[code.index('function Guidance.coreCut'):code.index('function Guidance.creatureDown')]
            guard = block.index('if not step or step.key ~= "cut_core" then')
            self.assertLess(block.index('s.cut += 1'), guard, path)
            self.assertLess(block.index('stash(player, s, true)'), guard, path)


if __name__ == "__main__":
    unittest.main()
