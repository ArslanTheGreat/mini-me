"""NPC pass 11 round 16: Guidance.starterSpot validates the starter rock position."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round16(unittest.TestCase):

    def test_starter_spot_guard(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function starterSpot"):code.index("local function coreSpot")]
            self.assertIn("local ok, pos = pcall(function()", block, path)
            self.assertIn("return rock:GetPivot().Position", block, path)
            self.assertIn("if pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then", block, path)
            self.assertNotIn('if rock and rock:IsA("Model") then\n\t\treturn rock:GetPivot().Position', block, path)


if __name__ == "__main__":
    unittest.main()
