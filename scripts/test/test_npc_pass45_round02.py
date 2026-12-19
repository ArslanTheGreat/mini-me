"""NPC pass 45 round 02: TalkBox third row sits under the More button."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round02(unittest.TestCase):
    def test_round02_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{'section': ('local okRow = pcall(function()', 'limit.Parent = row'), 'needles': ('row.Size = UDim2.new(1, if index == MAX_LINES then -62 else -24, 0, 20)',)})


if __name__ == "__main__":
    unittest.main()
