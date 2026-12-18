"""NPC pass 14 round 03: People.animateWalk reads root velocity inside pcall on a BasePart"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round03(unittest.TestCase):

    def test_walk_velocity_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function animateWalk"):code.index("local function turnBody")]
            self.assertIn("local velocity = nil", block, path)
            self.assertIn('if entry.root and entry.root:IsA("BasePart") then', block, path)
            self.assertIn("local okVel, vel = pcall(function()", block, path)
            self.assertIn("return entry.root.AssemblyLinearVelocity", block, path)
            self.assertIn("if okVel then", block, path)
            self.assertNotIn("local velocity = entry.root and entry.root.AssemblyLinearVelocity", block, path)


if __name__ == "__main__":
    unittest.main()
