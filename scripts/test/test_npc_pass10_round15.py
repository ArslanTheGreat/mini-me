"""NPC pass 10 round 15: Guidance.tick ignores negative and non-finite pulls."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round15(unittest.TestCase):

    def test_pulls_sanitized(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            tick = code[code.index("local function tick"):code.index("function Guidance.report")]
            self.assertIn('if type(pulls) == "number" and pulls == pulls and pulls ~= math.huge and pulls ~= -math.huge then', tick, path)
            self.assertIn("if pulls >= 0 then", tick, path)
            self.assertIn("pulls = math.floor(pulls)", tick, path)
            self.assertIn("s.pulls = pulls", tick, path)
            self.assertLess(tick.index("if pulls >= 0 then"), tick.index("pulls = math.floor(pulls)"), path)


if __name__ == "__main__":
    unittest.main()
