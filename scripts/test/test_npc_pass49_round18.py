"""NPC pass 49 round 18: turning to the next page keeps the page count in step."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_fix, client_pair


class NpcPass49Round18(unittest.TestCase):
    def test_round18_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('more.Activated:Connect(function()', 'suppressNextHide = true'),
            'needles': (
                'local total = #shown + #moreLines',
                'box:SetAttribute("TalkPage", math.floor((nextStart - 1) / MAX_LINES) + 1)',
                'box:SetAttribute("TalkPages", math.max(1, math.ceil(total / MAX_LINES)))',
            ),
        })


if __name__ == '__main__':
    unittest.main()
