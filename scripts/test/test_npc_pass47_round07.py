"""NPC pass 47 round 07: talk opens at 8 to 10 studs and the NPC does not face the speaker."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round07(unittest.TestCase):
    def test_round07_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('local function turnBody', 'local function nearWalker'), 'needles': ('local reach = if entry.talkFace then 10 else 7', 'best < reach')})


if __name__ == '__main__':
    unittest.main()
