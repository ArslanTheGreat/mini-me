"""NPC pass 49 round 06: guidance retries a late Save load instead of looping to step 1."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import H, check_guidance


class NpcPass49Round06(unittest.TestCase):
    def test_round06_fault(self) -> None:
        check_guidance(**{
            'section': ('local state = {}', 'local function trimText(value: any): string'),
            'needles': (
                'local loaded = {}',
                'if loaded[player] then',
                'if not profile then',
                'return s',
                'loaded[player] = true',
            ),
        })
        for path in (H.BETA / "server/Guidance.luau", H.MAP / "Server/Guidance.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('loaded[player] = nil', code, path)
            self.assertLess(code.index('Players.PlayerRemoving:Connect'), code.index('loaded[player] = nil'), path)


if __name__ == '__main__':
    unittest.main()
