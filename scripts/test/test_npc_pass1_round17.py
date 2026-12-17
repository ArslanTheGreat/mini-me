"""NPC pass 1 round 17: WorldMotionClient skips R6 People and writes joint C0 only."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round17(unittest.TestCase):
    def test_worldmotion_leaves_r6_people_alone(self) -> None:
        for path in (H.BETA / "client" / "WorldMotionClient.luau", H.MAP / "Client" / "WorldMotionClient.luau"):
            src = H.text(path)
            code = H.code_only(src)
            self.assertNotIn(".Transform", code)
            self.assertIn('m:GetAttribute("PersonId") ~= nil', code)
            self.assertIn("base = work.C0", code)
            self.assertIn("base = joint.C0", code)
            self.assertIn("c.joint.C0 = c.base * CFrame.Angles(s * c.cfg.amp, 0, 0)", code)
        self.assertEqual(
            H.text(H.BETA / "client" / "WorldMotionClient.luau"),
            H.text(H.MAP / "Client" / "WorldMotionClient.luau"),
            "WorldMotionClient BETA and map copy must match",
        )


if __name__ == "__main__":
    unittest.main()
