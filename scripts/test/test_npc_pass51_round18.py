"""NPC pass 51 round 18: a vanished speaker clears its hold and return timers and counts the talk."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_fix, server_pair


class NpcPass51Round18(unittest.TestCase):
    def test_round18_fault(self) -> None:
        check_fix(server_pair('NpcTalk.luau'), **{
            'section': ('local function closeLostSpeakers()', 'function NpcTalk.start()'),
            'needles': (
                'previous.who:SetAttribute("HG_TalkHold", nil)',
                'previous.who:SetAttribute("HG_TalkReturn", nil)',
                'finishGuidance(player, previous.who)',
            ),
        })


if __name__ == "__main__":
    unittest.main()
