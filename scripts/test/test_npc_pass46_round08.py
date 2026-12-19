"""NPC pass 46 round 08: a failed dialog lookup sends an empty talk instead of the default lines."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round08(unittest.TestCase):
    def test_round08_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'section': ('prompt.Triggered:Connect(function(player)', 'dressed += 1'), 'flat': ('if #lines == 0 then lines = NpcTalk.DEFAULT end',)})


if __name__ == "__main__":
    unittest.main()
