"""NPC pass 45 round 15: TownFolk leaves a refused loop walker standing at the origin."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round15(unittest.TestCase):
    def test_round15_fault(self) -> None:
        check_fix((H.BETA / 'server/TownFolk.luau', H.MAP / 'Server/TownFolk.luau'), **{'section': ('function TownFolk.start', 'local humans = 0'), 'needles': ('for _, entry in ipairs(People.tracked or {}) do', 'People.stand(model, look)')})


if __name__ == "__main__":
    unittest.main()
