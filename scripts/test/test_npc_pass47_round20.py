"""NPC pass 47 round 20: pulled DeepWell girl has no cheer idle pose after Summon."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round20(unittest.TestCase):
    def test_round20_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('local function animateIdle', 'local function animateWalk'), 'needles': ('GetAttribute("CheerUntil")', 'local cheering = cheerUntil ~= nil', 'local cheerLift', 'CFrame.Angles(-cheerLift', 'rig.root.joint.C0 = rig.root.base * CFrame.new(0, hop, 0)')})


if __name__ == '__main__':
    unittest.main()
