"""NPC pass 12 round 16: Guidance.restore validates awardPartial indices as whole steps"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round16(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function restore"):code.index("local function legacyKind")]
            self.assertIn('type(i) == "number" and i == i and math.abs(i) ~= math.huge and i == math.floor(i) and i >= 1 and i <= #STEPS + 1', block, path)
            self.assertIn("s.awardPartial[i] = { dust = part.dust == true, exp = (part.exp == true or part.glimmer == true) }", block, path)


if __name__ == "__main__":
    unittest.main()
