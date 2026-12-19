"""NPC pass 12 round 19: DeepWell.rollOnce sanitizes a corrupt owned collection count"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round19(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function rollOnce"):code.index("local function beginPaidPull")]
            self.assertIn("local rawOwned = p.collection[girl.id]", block, path)
            self.assertIn('local owned = if type(rawOwned) == "number" and rawOwned == rawOwned and math.abs(rawOwned) ~= math.huge and rawOwned > 0 then math.floor(rawOwned) else 0', block, path)
            self.assertNotIn("local owned = p.collection[girl.id] or 0", block, path)


if __name__ == "__main__":
    unittest.main()
