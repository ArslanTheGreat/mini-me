"""NPC pass 49 round 08: reaching dark basalt is saved at once so rejoin keeps the descent."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import H, check_guidance


class NpcPass49Round08(unittest.TestCase):
    def test_round08_fault(self) -> None:
        check_guidance(**{
            'section': ('if rootY and rootY < -55 then', 'sweepCheck(player)'),
            'needles': (
                's.dark = 1',
                'stash(player, s, true)',
            ),
        })
        for path in (H.BETA / "server/Guidance.luau", H.MAP / "Server/Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index('if rootY and rootY < -55 then'):code.index('sweepCheck(player)')]
            self.assertLess(block.index('s.dark = 1'), block.index('stash(player, s, true)'), path)


if __name__ == '__main__':
    unittest.main()
