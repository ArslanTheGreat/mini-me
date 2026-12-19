"""NPC pass 51 round 19: a click switch counts the old speaker talk even when that speaker is gone."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import H, check_fix, server_pair


class NpcPass51Round19(unittest.TestCase):
    def test_round19_fault(self) -> None:
        pair = server_pair('NpcTalk.luau')
        check_fix(pair, **{
            'section': ('local function clickSpeak(player, model)', 'local function attachClick'),
            'flat': (
                'if previous ~= nil and previous.who ~= nil and previous.who ~= model then finishGuidance(player, previous.who) end',
                'if previous and previous.who and previous.who ~= model and okPrevParent and prevAlive then',
            ),
        })
        for path in pair:
            code = H.code_only(H.text(path))
            block = code[code.index('local function clickSpeak(player, model)'):code.index('local function attachClick')]
            self.assertLess(block.index('if previous ~= nil and previous.who ~= nil and previous.who ~= model then'), block.index('if previous and previous.who and previous.who ~= model and okPrevParent and prevAlive then'), path)
            self.assertLess(block.index('finishGuidance(player, previous.who)'), block.index('if previous and previous.who and previous.who ~= model and okPrevParent and prevAlive then'), path)


if __name__ == "__main__":
    unittest.main()
