"""NPC pass 47 round 11: walker jitters at a reached waypoint because it keeps driving one frame."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round11(unittest.TestCase):
    def test_round11_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('if gap < WAYPOINT_RADIUS then', 'local okVel, velocity = pcall(function()'), 'needles': ('entry.humanoid:MoveTo(anchor)', 'entry.moving = false')})


if __name__ == '__main__':
    unittest.main()
