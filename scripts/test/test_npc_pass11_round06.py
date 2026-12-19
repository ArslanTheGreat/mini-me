"""NPC pass 11 round 06: TownFolk.pathPointOk validates Y as well as X and Z."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round06(unittest.TestCase):

    def test_path_point_y(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function pathPointOk"):code.index("local function pathSamples")]
            self.assertIn("local ok, x, y, z = pcall(function()", block, path)
            self.assertIn("return point.X, point.Y, point.Z", block, path)
            self.assertIn("return ok and finite(x) and finite(y) and finite(z)", block, path)


if __name__ == "__main__":
    unittest.main()
