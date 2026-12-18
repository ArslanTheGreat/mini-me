"""NPC pass 17 round 08: NpcTalk.lastLineFor guards the said IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round08(unittest.TestCase):

    def test_lastline_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function lastLineFor"):code.index("local started = false")]
            self.assertIn("local okSaid, isSaid = pcall(function()", block, path)
            self.assertIn('return said:IsA("StringValue")', block, path)
            self.assertIn("if not okSaid or not isSaid then", block, path)
            self.assertNotIn('if said and not said:IsA("StringValue") then', block, path)


if __name__ == "__main__":
    unittest.main()
