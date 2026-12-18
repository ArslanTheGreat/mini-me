"""NPC pass 12 round 11: TalkBox.viewport reads ViewportSize X and Y inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round11(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function viewport"):code.index("local function short")]
            self.assertIn("local ok, sx, sy = pcall(function()", block, path)
            self.assertIn("return size.X, size.Y", block, path)
            self.assertIn("local w = if ok then finiteNumber(sx, 1280) else 1280", block, path)
            self.assertIn("local h = if ok then finiteNumber(sy, 720) else 720", block, path)


if __name__ == "__main__":
    unittest.main()
