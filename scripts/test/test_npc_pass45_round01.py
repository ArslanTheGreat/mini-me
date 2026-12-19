"""NPC pass 45 round 01: TalkBox long lines wrap and clip in the talk box."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round01(unittest.TestCase):
    def test_round01_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{'section': ('local okRow = pcall(function()', 'limit.Parent = row'), 'needles': ('row.TextWrapped = false', 'row.TextScaled = true')})


if __name__ == "__main__":
    unittest.main()
