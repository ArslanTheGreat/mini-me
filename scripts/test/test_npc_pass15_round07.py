"""NPC pass 15 round 07: People heartbeat reads root velocity inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round07(unittest.TestCase):

    def test_heartbeat_velocity_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("if waypointOk(target) then"):code.index("animateWalk(entry, dt, moving)")]
            self.assertIn("local okVel, velocity = pcall(function()", block, path)
            self.assertIn("return root.AssemblyLinearVelocity", block, path)
            self.assertIn("if not okVel then", block, path)
            self.assertNotIn("local velocity = root.AssemblyLinearVelocity", block, path)


if __name__ == "__main__":
    unittest.main()
