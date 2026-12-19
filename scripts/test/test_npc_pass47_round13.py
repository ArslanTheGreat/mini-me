"""NPC pass 47 round 13: a stander or sitter keeps the last walk stride pose in its R6 joints."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round13(unittest.TestCase):
    def test_round13_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('function People.stand', 'function People.sit'), 'needles': ('rig.leftShoulder.joint.C0 = rig.leftShoulder.base', 'rig.rightHip.joint.C0 = rig.rightHip.base', 'walkPhase = 0')})


if __name__ == '__main__':
    unittest.main()
