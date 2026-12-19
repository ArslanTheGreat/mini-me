"""NPC pass 45 round 07: NpcTalk counts and wires a model whose talk prompt could not be made."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round07(unittest.TestCase):
    def test_round07_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'section': ('function NpcTalk.start', 'local orphans = {}'), 'flat': ('if not prompt then continue end pcall(function() totalPrompts += 1 end)',)})


if __name__ == "__main__":
    unittest.main()
