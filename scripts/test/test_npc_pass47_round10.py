"""NPC pass 47 round 10: walker resumes from a pause with stale timers and counters."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass47_helpers import check_fix


class NpcPass47Round10(unittest.TestCase):
    def test_round10_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('if entry.paused then', 'if (entry.rest or 0) > 0 then'), 'needles': ('entry.rest = nil', 'entry.nudges = 0', 'entry.stuckCycles = 0', 'entry.moving = true')})


if __name__ == '__main__':
    unittest.main()
