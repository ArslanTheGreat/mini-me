"""NPC pass 49 round 16: tapping inside the talk box does not reach the catcher and close it."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_fix, client_pair


class NpcPass49Round16(unittest.TestCase):
    def test_round16_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('local okBox = pcall(function()', 'box.Parent = screen'),
            'needles': ('box.Active = true',),
        })


if __name__ == '__main__':
    unittest.main()
