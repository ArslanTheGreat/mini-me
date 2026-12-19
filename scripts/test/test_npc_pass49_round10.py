"""NPC pass 49 round 10: the Talk prompt can be tapped on a phone."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_fix, server_pair


class NpcPass49Round10(unittest.TestCase):
    def test_round10_fault(self) -> None:
        check_fix(server_pair('NpcTalk.luau'), **{
            'section': ('prompt.MaxActivationDistance = NpcTalk.REACH', 'prompt.RequiresLineOfSight = false'),
            'flat': ('pcall(function() prompt.ClickablePrompt = true end)',),
        })


if __name__ == '__main__':
    unittest.main()
