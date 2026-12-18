"""NPC pass 10 round 05: People.nearWalker skips corrupt other-walker roots."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round05(unittest.TestCase):

    def test_near_walker_finite_root(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function nearWalker"):code.index("RunService.Heartbeat")]
            self.assertIn('if other ~= entry and other.waypoints and other.root and other.root.Parent and other.root:IsA("BasePart") then', block, path)
            self.assertIn("local here = other.root.Position", block, path)
            self.assertIn("if here and finite(here.X) and finite(here.Y) and finite(here.Z) then", block, path)
            self.assertIn("local delta = here - anchor", block, path)
            self.assertNotIn("local delta = other.root.Position - anchor", block, path)


if __name__ == "__main__":
    unittest.main()
