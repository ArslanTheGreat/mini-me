"""NPC pass 46 round 12: a walker stuck again and again never respawns on its next waypoint."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round12(unittest.TestCase):
    def test_round12_fault(self) -> None:
        check_fix((H.BETA / 'server/People.luau', H.MAP / 'Server/People.luau'), **{'section': ('RunService.Heartbeat:Connect', 'People.tracked = tracked'), 'needles': ('entry.stuckCycles = (entry.stuckCycles or 0) + 1', 'if (entry.stuckCycles or 0) >= 3 then', 'entry.root.CFrame = CFrame.new(target,', 'entry.stuckCycles = 0')})


if __name__ == "__main__":
    unittest.main()
