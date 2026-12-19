"""NPC pass 47 round 04: cast model left with a second baked TalkPrompt prompt."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round04(unittest.TestCase):
    def test_round04_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'section': ('if not prompt and isCastNpc(model) then', 'if not prompt then'), 'needles': ('extraPrompts', 'd.Name == "TalkPrompt"', 'd ~= prompt', 'd:Destroy()')})


if __name__ == '__main__':
    unittest.main()
