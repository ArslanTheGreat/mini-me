"""NPC pass 47 round 18: DeepWell girls keep stale talk state and turn away from the portal."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round18(unittest.TestCase):
    def test_round18_fault(self) -> None:
        check_fix((H.BETA / 'server/DeepWell.luau', H.MAP / 'Server/DeepWell.luau'), **{'needles': ('model:SetAttribute("HG_HomeOnly", true)', 'model:SetAttribute("HG_TalkReturn", nil)', 'model:SetAttribute("HG_TalkUserId", nil)')})


if __name__ == '__main__':
    unittest.main()
