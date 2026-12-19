"""NPC pass 50 round 12: the More button does not flash grey when pressed on phone or PC."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_fix, client_pair


class NpcPass50Round12(unittest.TestCase):
    def test_round12_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('if not okMore then', 'more.Activated:Connect(function()'),
            'needles': ('more.AutoButtonColor = false',),
        })


if __name__ == '__main__':
    unittest.main()
