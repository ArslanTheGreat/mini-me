"""NPC pass 49 round 05: an offered step keeps its NPC hint after a talk until accepted."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import H, check_guidance


class NpcPass49Round05(unittest.TestCase):
    def test_round05_fault(self) -> None:
        check_guidance(**{
            'section': ('function Guidance.talkDone(player: Player, who: any)', 'function Guidance.accept'),
            'needles': (
                'local step = STEPS[s.step]',
                'local spec = NPC_HINTS[step.key]',
                'if not spec or not npcMatches(who, spec) then',
                'if not s.accepted then',
                's.npcDoneKey = step.key',
                'stash(player, s, true)',
                'publish(player)',
            ),
        })
        for path in (H.BETA / "server/Guidance.luau", H.MAP / "Server/Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index('function Guidance.talkDone'):code.index('function Guidance.accept')]
            self.assertLess(block.index('if not s.accepted then'), block.index('s.npcDoneKey = step.key'), path)


if __name__ == '__main__':
    unittest.main()
