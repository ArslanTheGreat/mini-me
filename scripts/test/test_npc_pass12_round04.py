"""NPC pass 12 round 04: People heartbeat normalizes a corrupt walker waypoint index."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round04(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            start = code.index("if entry.humanoid and entry.waypoints and root and root.Parent then")
            block = code[start:code.index("elseif entry.rig then", start)]
            self.assertIn('if type(entry.index) ~= "number" or entry.index ~= entry.index', block, path)
            self.assertIn("entry.index = 1", block, path)
            self.assertIn("entry.index ~= math.floor(entry.index)", block, path)


if __name__ == "__main__":
    unittest.main()
