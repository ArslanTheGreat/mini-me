"""NPC pass 49 round 15: tapping outside does not flash the full-screen talk catcher grey."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_fix, client_pair


class NpcPass49Round15(unittest.TestCase):
    def test_round15_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('catcher = Instance.new("TextButton")', 'catcher.Parent = screen'),
            'needles': ('catcher.AutoButtonColor = false',),
        })


if __name__ == '__main__':
    unittest.main()
