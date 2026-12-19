"""NPC pass 47 round 15: idle and walk joint C0 writes are not guarded and could stop all R6 motion."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round15(unittest.TestCase):
    def test_round15_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'needles': ('pcall(function() rig.leftHip.joint.C0 = rig.leftHip.base * CFrame.Angles(swing * amp, 0, 0) end)', 'pcall(function() rig.leftShoulder.joint.C0 = rig.leftShoulder.base * CFrame.Angles(-cheerLift, 0, math.rad(2.0) * breath) end)')})


if __name__ == '__main__':
    unittest.main()
