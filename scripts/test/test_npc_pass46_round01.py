"""NPC pass 46 round 01: talk box stays open over an open card reveal."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round01(unittest.TestCase):
    def test_round01_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{'section': ('local function panelOpen', 'local function bindRemote'), 'needles': ('HG_RevealCardOpen', 'flag == true or flag == "true"')})


if __name__ == "__main__":
    unittest.main()
