"""NPC pass 51 round 13: the fitted talk box clears the bottom bar so it never covers its buttons."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_fix, client_pair


class NpcPass51Round13(unittest.TestCase):
    def test_round13_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('local function fitTalkBox(vp, r)', 'local function place()'),
            'needles': (
                'return HudLayout.bottomBar(vp).row',
                'not HudLayout.crosses(c, bar)',
            ),
        })


if __name__ == "__main__":
    unittest.main()
