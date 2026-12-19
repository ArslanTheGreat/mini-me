"""NPC pass 46 round 20: a girl whose stand fails stays in the spawn folder at the origin on repeat spawns."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round20(unittest.TestCase):
    def test_round20_fault(self) -> None:
        check_fix((H.BETA / 'server/DeepWell.luau', H.MAP / 'Server/DeepWell.luau'), **{'section': ('local function spawnGirls', 'function DeepWell.pulse'), 'needles': ('local standOk = false', 'if not standOk then', 'DeepWell.girls[girl.id] = nil')})


if __name__ == "__main__":
    unittest.main()
