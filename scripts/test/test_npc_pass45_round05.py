"""NPC pass 45 round 05: TalkBox ignores the GearGui panel and stays open over gear."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round05(unittest.TestCase):
    def test_round05_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{'needles': ('local panels = { "HG_Bag", "HG_Gems", "HG_Shop", "GearGui" }',)})


if __name__ == "__main__":
    unittest.main()
