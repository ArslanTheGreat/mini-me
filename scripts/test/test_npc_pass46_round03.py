"""NPC pass 46 round 03: dying mid-dialog leaves the talk box open over the dead body."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round03(unittest.TestCase):
    def test_round03_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{'section': ('local function watch', 'local okWait = pcall'), 'needles': ('hum.Health', 'if okDead and isDead then')})


if __name__ == "__main__":
    unittest.main()
