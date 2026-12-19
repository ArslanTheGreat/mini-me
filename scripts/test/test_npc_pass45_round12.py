"""NPC pass 45 round 12: People.place raycasts onto other NPCs and stacks walkers."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round12(unittest.TestCase):
    def test_round12_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('local function place', 'People.place = place'), 'needles': ('for _, folderName in ipairs({ "TownFolk", "DeepWellGirls" }) do', 'params.FilterDescendantsInstances = ignore')})


if __name__ == "__main__":
    unittest.main()
