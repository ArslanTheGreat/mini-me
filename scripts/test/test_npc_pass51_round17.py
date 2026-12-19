"""NPC pass 51 round 17: death or respawn counts the talk even when the speaker is already gone."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import H, check_fix, server_pair


class NpcPass51Round17(unittest.TestCase):
    def test_round17_fault(self) -> None:
        pair = server_pair('NpcTalk.luau')
        check_fix(pair, **{
            'section': ('local function resetPlayerTalk(player)', 'local function closeLostSpeakers()'),
            'needles': (
                'finishGuidance(player, previous.who)',
                'previous.who:SetAttribute("HG_TalkReturn", nil)',
            ),
        })
        for path in pair:
            code = H.code_only(H.text(path))
            block = code[code.index('local function resetPlayerTalk(player)'):code.index('local function closeLostSpeakers()')]
            self.assertLess(block.index('finishGuidance(player, previous.who)'), block.index('local okAlive, alive = pcall(function()'), path)
            self.assertIn('previous.who:SetAttribute("HG_TalkReturn", nil)', block, path)


if __name__ == "__main__":
    unittest.main()
