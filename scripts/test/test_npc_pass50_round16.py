"""NPC pass 50 round 16: the outside-tap catcher is Active so taps outside close on phone and PC."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_fix, client_pair


class NpcPass50Round16(unittest.TestCase):
    def test_round16_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('catcher = Instance.new("TextButton")', 'catcher.Parent = screen'),
            'needles': ('catcher.AutoButtonColor = false', 'catcher.Active = true'),
        })


if __name__ == '__main__':
    unittest.main()
