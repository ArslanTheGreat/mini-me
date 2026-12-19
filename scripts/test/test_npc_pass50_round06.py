"""NPC pass 50 round 06: a late Save profile refreshes the drawn hint at once."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import H, check_guidance


class NpcPass50Round06(unittest.TestCase):
    def test_round06_fault(self) -> None:
        check_guidance(**{
            'section': ('local state = {}', 'local function record(player: Player)'),
            'needles': ('local publishPlayer: any = nil',),
        })
        check_guidance(**{
            'section': ('local function record(player: Player)', 'local function trimText(value: any): string'),
            'needles': ('if publishPlayer then', 'pcall(publishPlayer, player)'),
        })
        check_guidance(**{
            'section': ('local function publish(player: Player)', 'local function canAccept(player: Player)'),
            'needles': ('publishPlayer = publish',),
        })
        for path in (H.BETA / 'server/Guidance.luau', H.MAP / 'Server/Guidance.luau'):
            code = H.code_only(H.text(path))
            self.assertLess(code.index('local publishPlayer: any = nil'), code.index('local function record(player: Player)'), path)
            self.assertLess(code.index('local function publish(player: Player)'), code.index('publishPlayer = publish'), path)


if __name__ == '__main__':
    unittest.main()
