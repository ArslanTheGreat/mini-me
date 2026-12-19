"""NPC pass 46 round 02: talk box stays open during the ultimate cinema card."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round02(unittest.TestCase):
    def test_round02_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{'section': ('local function panelOpen', 'local function bindRemote'), 'needles': ('HG_CinemaPlaying', 'player:GetAttribute("HG_CinemaPlaying")')})


if __name__ == "__main__":
    unittest.main()
