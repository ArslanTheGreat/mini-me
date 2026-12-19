"""NPC pass 50 round 15: the Close button sinks its tap and closes once, without a double close."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_fix, client_pair


class NpcPass50Round15(unittest.TestCase):
    def test_round15_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('if not okCloseMake then', 'close.Activated:Connect(TalkBox.hide)'),
            'needles': ('close.Active = true',),
        })


if __name__ == '__main__':
    unittest.main()
