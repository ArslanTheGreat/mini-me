"""NPC pass 14 round 14: TalkBox.humanoid guards the character lookup with pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round14(unittest.TestCase):

    def test_humanoid_guard(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function humanoid"):code.index("local function finiteNumber")]
            self.assertIn("if not character then", block, path)
            self.assertIn("local okChar, hum = pcall(function()", block, path)
            self.assertIn('return character:FindFirstChildOfClass("Humanoid")', block, path)
            self.assertIn("return if okChar then hum else nil", block, path)
            self.assertNotIn('return character and character:FindFirstChildOfClass("Humanoid") or nil', block, path)


if __name__ == "__main__":
    unittest.main()
