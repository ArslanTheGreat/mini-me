"""NPC pass 51 round 05: talking to an NPC early remembers every step that names that NPC."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import H, check_guidance


class NpcPass51Round05(unittest.TestCase):
    def test_round05_fault(self) -> None:
        check_guidance(**{
            'section': ('function Guidance.talkDone(player: Player, who: any)', 'function Guidance.accept'),
            'needles': (
                'local remembered = false',
                'for key, hint in pairs(NPC_HINTS) do',
                'if npcMatches(who, hint) and s.talked[key] ~= true then',
                's.talked[key] = true',
                'remembered = true',
                'if remembered then',
                'stash(player, s, true)',
                'local spec = NPC_HINTS[step.key]',
            ),
        })
        for path in (H.BETA / 'server/Guidance.luau', H.MAP / 'Server/Guidance.luau'):
            code = H.code_only(H.text(path))
            block = code[code.index('function Guidance.talkDone'):code.index('function Guidance.accept')]
            self.assertLess(block.index('if remembered then'), block.index('local spec = NPC_HINTS[step.key]'), path)


if __name__ == "__main__":
    unittest.main()
