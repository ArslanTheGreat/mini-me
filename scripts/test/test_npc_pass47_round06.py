"""NPC pass 47 round 06: speaker name leaks a placeholder or internal model id."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round06(unittest.TestCase):
    def test_round06_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'section': ('local function internalName', 'local function lastLineFor'), 'needles': ('not internalName(shown)', 'if type(shown) == "string" and internalName(shown) then', '^Person_', '^Girl_')})


if __name__ == '__main__':
    unittest.main()
