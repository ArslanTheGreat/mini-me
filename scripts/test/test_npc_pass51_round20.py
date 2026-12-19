"""NPC pass 51 round 20: a prompt switch counts the old speaker talk even when that speaker is gone."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import H, check_fix, server_pair


class NpcPass51Round20(unittest.TestCase):
    def test_round20_fault(self) -> None:
        pair = server_pair('NpcTalk.luau')
        check_fix(pair, **{
            'section': ('prompt.Triggered:Connect(function(player)', 'local orphans = {}'),
            'flat': (
                'if previous ~= nil and previous.who ~= nil and previous.who ~= model then finishGuidance(player, previous.who) end',
                'if okOldSpeaker and isOldSpeaker then',
            ),
        })
        for path in pair:
            code = H.code_only(H.text(path))
            block = code[code.index('prompt.Triggered:Connect(function(player)'):code.index('local orphans = {}')]
            self.assertLess(block.index('if previous ~= nil and previous.who ~= nil and previous.who ~= model then'), block.index('local okOldSpeaker, isOldSpeaker'), path)
            self.assertLess(block.index('finishGuidance(player, previous.who)'), block.index('local okOldSpeaker, isOldSpeaker'), path)


if __name__ == "__main__":
    unittest.main()
