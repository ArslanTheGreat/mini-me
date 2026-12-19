"""NPC pass 47 round 05: baked cast prompt shows a blank or internal label."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round05(unittest.TestCase):
    def test_round05_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'section': ('local okKeep, keepObjectText', 'if not keepObjectText then'), 'needles': ('okCastLabel', 'internalLabel', 'prompt.ObjectText = NpcTalk.PROMPT')})


if __name__ == '__main__':
    unittest.main()
