"""NPC pass 10 round 18: DeepWell.copyCollection rejects corrupt collection counts."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round18(unittest.TestCase):

    def test_copy_collection_sanitizes_counts(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function copyCollection"):code.index("local function saveProfile")]
            self.assertIn('if type(id) == "string" and type(count) == "number" and count == count and math.abs(count) ~= math.huge and count >= 0 then', block, path)
            self.assertIn("out[id] = math.floor(count)", block, path)
            self.assertNotIn("out[id] = count", block, path)


if __name__ == "__main__":
    unittest.main()
