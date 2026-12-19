"""NPC pass 47 round 08: NPC faces the nearest player instead of the player who opened the talk."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round08(unittest.TestCase):
    def test_round08_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('local okHold, hold = pcall(function()', 'if nearWalker(entry, anchor) then'), 'needles': ('GetAttribute("HG_TalkUserId")', 'Players.GetPlayerByUserId', 'entry.talkFace = held', 'nearest, best = facePos, faceDistance')})


if __name__ == '__main__':
    unittest.main()
