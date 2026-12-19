"""NPC pass 45 round 04: TalkBox speaker header has no scale limit under Close."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round04(unittest.TestCase):
    def test_round04_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{'section': ('who.Position = UDim2.new(0, 12, 0, 6)', 'who.Parent = box'), 'needles': ('who.TextScaled = true', 'whoLimit.MaxTextSize = TEXT', 'whoLimit.Parent = who')})


if __name__ == "__main__":
    unittest.main()
