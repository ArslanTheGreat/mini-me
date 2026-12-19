"""NPC pass 14 round 17: Guidance.tick rejects a non-Instance player Character"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round17(unittest.TestCase):

    def test_tick_character_guard(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function tick"):code.index("function Guidance.report")]
            self.assertIn('if ch ~= nil and typeof(ch) ~= "Instance" then', block, path)
            self.assertIn("ch = nil", block, path)
            self.assertLess(block.index("ch = nil"), block.index('local root = ch and (ch:FindFirstChild("HumanoidRootPart") or ch.PrimaryPart)'), path)


if __name__ == "__main__":
    unittest.main()
