"""NPC pass 45 round 19: DeepWell portal prompt is dead when the Portal step part is missing."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round19(unittest.TestCase):
    def test_round19_fault(self) -> None:
        check_fix((H.BETA / 'server/DeepWell.luau', H.MAP / 'Server/DeepWell.luau'), **{'section': ('local function buildPortal', 'function DeepWell.pulse'), 'flat': ('if prompt and not prompt.Parent then prompt.Parent = model end',)})


if __name__ == "__main__":
    unittest.main()
