"""NPC pass 15 round 20: DeepWell.rollOnce guards a non-table profile collection"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round20(unittest.TestCase):

    def test_rollonce_collection(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function rollOnce"):code.index("local function beginPaidPull")]
            self.assertIn('if type(p.collection) ~= "table" then', block, path)
            self.assertIn("p.collection = {}", block, path)
            self.assertIn('local rawOwned = p.collection[girl.id]', block, path)


if __name__ == "__main__":
    unittest.main()
