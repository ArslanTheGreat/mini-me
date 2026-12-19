"""NPC pass 51 round 15: when no clear band exists the talk box hides instead of covering the guide."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_fix, client_pair


class NpcPass51Round15(unittest.TestCase):
    def test_round15_fault(self) -> None:
        pair = client_pair('TalkBox.luau')
        check_fix(pair, **{
            'section': ('local function fitTalkBox(vp, r)', 'local function place()'),
            'needles': ('return nil',),
        })
        check_fix(pair, **{
            'section': ('local function place()', 'function TalkBox.say(name, lines)'),
            'needles': (
                'if okFit then',
                'if fitted == nil then',
                'box.Visible = false',
                'return',
            ),
        })


if __name__ == "__main__":
    unittest.main()
