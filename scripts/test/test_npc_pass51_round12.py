"""NPC pass 51 round 12: the fitted talk box stays on screen and clears the guidance hint and top chrome."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_fix, client_pair


class NpcPass51Round12(unittest.TestCase):
    def test_round12_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('local function fitTalkBox(vp, r)', 'local function place()'),
            'needles': (
                'return HudLayout.topBar(vp), HudLayout.banner(vp), HudLayout.hint(vp)',
                'c.y >= HudLayout.TALK_MARGIN',
                'c.x + c.w <= vp.w - HudLayout.TALK_MARGIN',
                'c.y + c.h <= vp.h - HudLayout.TALK_MARGIN',
                'not HudLayout.crosses(c, top)',
                'not HudLayout.crosses(c, banner)',
                'not HudLayout.crosses(c, hint)',
            ),
        })


if __name__ == "__main__":
    unittest.main()
