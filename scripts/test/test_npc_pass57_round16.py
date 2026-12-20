"""Pass 57 round 16: People facingBlocked ray excludes walker and all player characters."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass57_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('People'):
            s=H.text(p)
            for needle in (
                'local function facingBlocked(entry, here: Vector3, nearest: Vector3): boolean',
                'params.FilterType = Enum.RaycastFilterType.Exclude',
                'if entry.model then',
                'for _, plr in ipairs(Players:GetPlayers()) do',
                'params.FilterDescendantsInstances = exclude',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
