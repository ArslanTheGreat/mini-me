"""NPC pass 48 round 17: TalkBox closes over the open card collection binder."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_fix
from scripts.test import npc_v794_helpers as H


class NpcPass48Round17(unittest.TestCase):
    def test_round17_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{
            'section': ('local function panelOpen', 'local function bindRemote'),
            'needles': (
                'local cards = playerGui:FindFirstChild("GirlCards")',
                'cards:FindFirstChild("Collection", true)',
                'if tallEnough(page) then',
            ),
        })


if __name__ == '__main__':
    unittest.main()
