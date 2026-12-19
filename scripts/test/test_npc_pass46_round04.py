"""NPC pass 46 round 04: being moved away mid-dialog leaves the talk box open."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round04(unittest.TestCase):
    def test_round04_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{'needles': ('talkAnchor', 'local okMoved, moved = pcall(function()', '(pos - talkAnchor).Magnitude > 10', 'talkAnchor = anchorPos')})


if __name__ == "__main__":
    unittest.main()
