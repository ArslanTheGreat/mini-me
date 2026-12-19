"""NPC pass 45 round 06: TalkBox treats a disabled ScreenGui as open because a hidden tall child is visible."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round06(unittest.TestCase):
    def test_round06_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{'section': ('local function panelOpen', 'local function bindRemote'), 'flat': ('local okEnabled, enabled = pcall(function() return gui.Enabled end) if not okEnabled or enabled ~= false then',)})


if __name__ == "__main__":
    unittest.main()
