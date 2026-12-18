"""NPC pass 12 round 15: Guidance.bodyOf rejects a non-Instance model before IsA"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round15(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function bodyOf"):code.index("local function boardPad")]
            self.assertIn('if not model or typeof(model) ~= "Instance" then', block, path)
            self.assertIn("return nil", block, path)


if __name__ == "__main__":
    unittest.main()
