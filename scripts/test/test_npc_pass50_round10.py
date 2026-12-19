"""NPC pass 50 round 10: one phone tap that fires both prompt and click does not open then close."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_fix, server_pair


class NpcPass50Round10(unittest.TestCase):
    def test_round10_fault(self) -> None:
        pair = server_pair('NpcTalk.luau')
        check_fix(pair, **{
            'section': ('NpcTalk.SECOND_PRESS = 12', 'local function clipLineChars'),
            'needles': ('NpcTalk.DOUBLE_EVENT = 0.35',),
        })
        check_fix(pair, **{
            'section': ('function NpcTalk.start()', 'local remote = ReplicatedStorage'),
            'needles': ('NpcTalk.DOUBLE_EVENT = 0.35',),
        })
        check_fix(pair, **{
            'section': ('local function clickSpeak(player, model)', 'local function attachClick(model)'),
            'flat': (
                'if previous and previous.who == model and recent and now - previousAt < NpcTalk.DOUBLE_EVENT then return end',
                'if previous and previous.who == model and recent and now - previousAt < NpcTalk.SECOND_PRESS then',
            ),
        })
        check_fix(pair, **{
            'section': ('prompt.Triggered:Connect(function(player)', 'local orphans = {}'),
            'flat': (
                'if previous and previous.who == model and recent and now - previousAt < NpcTalk.DOUBLE_EVENT then return end',
                'if previous and previous.who == model and recent and now - previousAt < NpcTalk.SECOND_PRESS then',
            ),
        })


if __name__ == '__main__':
    unittest.main()
