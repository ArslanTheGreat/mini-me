"""NPC pass 46 round 18: Summon stays dead when the portal model has no Portal step part."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round18(unittest.TestCase):
    def test_round18_fault(self) -> None:
        check_fix((H.BETA / 'server/DeepWell.luau', H.MAP / 'Server/DeepWell.luau'), **{'section': ('function DeepWell.start()', 'return DeepWell'), 'needles': ('local okFallbackPrompt, fallbackPrompt = pcall(function()', 'portal:FindFirstChild("Summon", true)', 'prompt = fallbackPrompt')})


if __name__ == "__main__":
    unittest.main()
