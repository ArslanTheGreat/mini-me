"""NPC pass 9 round 10: TownFolk.clearAt treats non-finite transparency as blocking."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round10(unittest.TestCase):

    def test_clear_at_finite_transparency(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            clear = code[code.index("local function clearAt"):code.index("local doors:")]
            self.assertIn("local okFields, tr, collide = pcall(function()", clear, path)
            self.assertIn("return part.Transparency, part.CanCollide", clear, path)
            self.assertIn('type(tr) ~= "number"', clear, path)
            self.assertIn("tr ~= tr", clear, path)
            self.assertIn("math.abs(tr) == math.huge", clear, path)
            self.assertIn("tr < 1", clear, path)
            self.assertNotIn("(part.CanCollide or part.Transparency < 1)", clear, path)


if __name__ == "__main__":
    unittest.main()
