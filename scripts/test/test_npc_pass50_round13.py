"""NPC pass 50 round 13: the Close button does not flash grey when pressed on phone or PC."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_fix, client_pair


class NpcPass50Round13(unittest.TestCase):
    def test_round13_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('if not okCloseMake then', 'close.Activated:Connect(TalkBox.hide)'),
            'needles': ('close.AutoButtonColor = false',),
        })


if __name__ == '__main__':
    unittest.main()
