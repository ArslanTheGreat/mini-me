"""NPC pass 46 round 07: a player who leaves and rejoins can inherit stale talk state."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round07(unittest.TestCase):
    def test_round07_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'section': ('function NpcTalk.start()', 'return NpcTalk'), 'needles': ('Players.PlayerAdded:Connect(function(player)', 'resetPlayerTalk(player)')})


if __name__ == "__main__":
    unittest.main()
