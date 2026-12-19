"""NPC pass 47 round 16: TownFolk display copy leaks raw Person_ or underscore ids."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round16(unittest.TestCase):
    def test_round16_fault(self) -> None:
        check_fix((H.BETA / 'server/TownFolk.luau', H.MAP / 'Server/TownFolk.luau'), **{'section': ('local FOLK_NAMES', 'local function floorAt'), 'needles': ('string.gsub(raw, "^Person_", "")', 'string.gsub(raw, "^Girl_", "")', 'FOLK_NAMES[id]', 'return "Villager"')})


if __name__ == '__main__':
    unittest.main()
