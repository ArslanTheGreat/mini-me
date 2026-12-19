"""NPC pass 16 round 07: NpcTalk.isPerson rejects a non-string model Name"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round07(unittest.TestCase):

    def test_isperson_name_string(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function isPerson"):code.index("local function titleName")]
            self.assertIn('if type(model.Name) ~= "string" then', block, path)
            self.assertIn("return false", block, path)
            self.assertIn('if string.sub(model.Name, 1, 5) == "Girl_" then', block, path)


if __name__ == "__main__":
    unittest.main()
