"""NPC pass 45 round 08: NpcTalk shows the raw model name for legacy uppercase PersonId."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round08(unittest.TestCase):
    def test_round08_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'section': ('local function nameFor(model)', 'local function lastLineFor(model)'), 'needles': ('string.lower(trim(personId))', 'NpcTalk.NAMES[lowerId]')})


if __name__ == "__main__":
    unittest.main()
