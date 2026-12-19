"""NPC pass 48 round 18: TalkBox closes over an open card detail overlay."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_fix
from scripts.test import npc_v794_helpers as H


class NpcPass48Round18(unittest.TestCase):
    def test_round18_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{
            'section': ('local function panelOpen', 'local function bindRemote'),
            'needles': (
                'cards:FindFirstChild("Card detail", true)',
                'detail ~= nil and detail:IsA("GuiObject") and detail.Visible == true',
            ),
        })


if __name__ == '__main__':
    unittest.main()
