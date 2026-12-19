"""NPC pass 50 round 14: the More button sinks its tap so it cannot fall through and double close."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_fix, client_pair


class NpcPass50Round14(unittest.TestCase):
    def test_round14_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('if not okMore then', 'more.Activated:Connect(function()'),
            'needles': ('more.Active = true',),
        })


if __name__ == '__main__':
    unittest.main()
