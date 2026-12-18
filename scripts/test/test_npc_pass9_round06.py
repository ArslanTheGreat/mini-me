"""NPC pass 9 round 06: turnBody rejects non-finite directions and home look vectors."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round06(unittest.TestCase):

    def test_turn_body_finite_targets(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            turn = code[code.index("local function turnBody"):code.index("local function nearWalker")]
            # Pass 18 source commit a8b8ad584: the root Position read is guarded inside pcall.
            self.assertIn("local okHere, here = pcall(function()", turn, path)
            self.assertIn("return root.Position", turn, path)
            self.assertIn("if not okHere or not here or not finite(here.X) or not finite(here.Y) or not finite(here.Z) then", turn, path)
            self.assertIn("finite(dx) and finite(dz)", turn, path)
            self.assertIn("local okLook, look = pcall(function()", turn, path)
            self.assertIn("return entry.home.LookVector", turn, path)
            self.assertIn("finite(look.X) and finite(look.Z)", turn, path)
            self.assertNotIn("(dx * dx + dz * dz > 0.04)", turn, path)


if __name__ == "__main__":
    unittest.main()
