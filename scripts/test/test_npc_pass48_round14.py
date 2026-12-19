"""NPC pass 48 round 14: prompt talks clear the guidance hint on close and switch."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_fix
from scripts.test import npc_v794_helpers as H


class NpcPass48Round14(unittest.TestCase):
    def test_round14_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{
            'section': ('prompt.Triggered:Connect(function(player)', 'local orphans = {}'),
            'needles': (
                'finishGuidance(player, model)',
                'finishGuidance(player, previous.who)',
            ),
        })


if __name__ == '__main__':
    unittest.main()
