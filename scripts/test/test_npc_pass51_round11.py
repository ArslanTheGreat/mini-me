"""NPC pass 51 round 11: TalkBox measures the real guide panel and moves the box off it."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_fix, client_pair


class NpcPass51Round11(unittest.TestCase):
    def test_round11_fault(self) -> None:
        pair = client_pair('TalkBox.luau')
        check_fix(pair, **{
            'section': ('local function fitTalkBox(vp, r)', 'local function place()'),
            'needles': (
                'return HudLayout.guidePanel(vp)',
                'if not HudLayout.crosses(r, guide) then',
                'y = guide.y - HudLayout.TALK_GAP - r.h',
            ),
        })
        check_fix(pair, **{
            'section': ('local function place()', 'function TalkBox.say(name, lines)'),
            'needles': (
                'return fitTalkBox(vp, r)',
                'if type(fitted) == "table" then',
                'r = fitted',
            ),
        })


if __name__ == "__main__":
    unittest.main()
