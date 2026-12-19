"""NPC pass 47 round 02: manual close and second press clear the talk speaker and set return facing."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round02(unittest.TestCase):
    def test_round02_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'needles': ('endTalkFace(model)', 'endTalkFace(previous.who)', 'HG_TalkReturn')})


if __name__ == '__main__':
    unittest.main()
