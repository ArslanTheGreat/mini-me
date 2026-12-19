"""NPC pass 50 round 11: moving a speaker out of workspace closes the talk and clears its pages."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import H, server_pair, both_text


class NpcPass50Round11(unittest.TestCase):
    def test_round11_fault(self) -> None:
        code = H.code_only(both_text(server_pair('NpcTalk.luau')))
        block = code[code.index('local function closeLostSpeakers()'):code.index('function NpcTalk.start()')]
        flat = ' '.join(block.split())
        self.assertIn('previous.who:IsDescendantOf(workspace) == true', flat)
        self.assertIn('remote:FireClient(player, "", {})', flat)


if __name__ == '__main__':
    unittest.main()
