"""NPC pass 47 round 12: walker resumes from a waypoint rest with stale counters and motion state."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round12(unittest.TestCase):
    def test_round12_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('if (entry.rest or 0) > 0 then', 'local target = entry.waypoints[entry.index]'), 'needles': ('entry.moving = false', 'entry.nudges = 0', 'entry.stuckCycles = 0', 'entry.moving = true')})


if __name__ == '__main__':
    unittest.main()
