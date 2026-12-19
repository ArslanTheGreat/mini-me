"""NPC pass 47 round 03: reset, switch, leaving and lost speaker clear talk speaker and set return facing."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round03(unittest.TestCase):
    def test_round03_fault(self) -> None:
        for pair in ((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'),):
            beta, map_path = pair
            beta_text = H.text(beta)
            self.assertEqual(beta_text, H.text(map_path))
            self.assertGreaterEqual(beta_text.count('endTalkFace(model)'), 1)
            self.assertGreaterEqual(beta_text.count('endTalkFace(previous.who)'), 1)
            self.assertIn('model:SetAttribute("HG_TalkUserId", chosen)', beta_text)
            self.assertIn('model:SetAttribute("HG_TalkReturn", os.clock() + 1.5)', beta_text)


if __name__ == '__main__':
    unittest.main()
