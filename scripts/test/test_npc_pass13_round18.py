"""NPC pass 13 round 18: Guidance.snapshot keeps only whole awardPartial keys"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round18(unittest.TestCase):

    def test_snapshot_partial_keys(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function snapshot"):code.index("local function finiteNumber")]
            self.assertIn('local key = tonumber(index)', block, path)
            self.assertIn("if type(key) == \"number\" and key == key and math.abs(key) ~= math.huge and key == math.floor(key) and key >= 1 and key <= #STEPS + 1 then", block, path)
            self.assertIn("awardPartial[key] = { dust = part.dust == true, exp = (part.exp == true or part.glimmer == true) }", block, path)
            self.assertNotIn("awardPartial[index] = { dust = part.dust == true, exp = (part.exp == true or part.glimmer == true) }", block, path)


if __name__ == "__main__":
    unittest.main()
