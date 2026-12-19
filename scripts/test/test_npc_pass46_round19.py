"""NPC pass 46 round 19: both Deep Well girls face away from the portal on every spawn."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round19(unittest.TestCase):
    def test_round19_fault(self) -> None:
        check_fix((H.BETA / 'server/DeepWell.luau', H.MAP / 'Server/DeepWell.luau'), **{'section': ('local function spawnGirls', 'function DeepWell.pulse'), 'needles': ('local portalPoint = Vector3.new(DeepWell.PORTAL.X, spot.Y, DeepWell.PORTAL.Z)', 'People.stand(model, CFrame.lookAt(spot, portalPoint))')})


if __name__ == "__main__":
    unittest.main()
