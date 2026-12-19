"""NPC pass 47 round 17: name tag and talk header do not share the same clean display copy."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round17(unittest.TestCase):
    def test_round17_fault(self) -> None:
        check_fix((H.BETA / 'server/TownFolk.luau', H.MAP / 'Server/TownFolk.luau'), **{'section': ('local shownCopy = cleanCopy(cfg)', 'local safeLook = if type(cfg.look) == "table"'), 'needles': ('local shownCopy = cleanCopy(cfg)', 'model:SetAttribute("PersonName", shownCopy)', 'hum.DisplayName = shownCopy')})


if __name__ == '__main__':
    unittest.main()
