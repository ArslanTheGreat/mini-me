"""NPC pass 13 round 09: Guidance.snapshot keeps only whole awarded step keys"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round09(unittest.TestCase):

    def test_snapshot_awarded_keys(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function snapshot"):code.index("local function finiteNumber")]
            self.assertIn("local i = tonumber(index)", block, path)
            self.assertIn("if done and type(i) == \"number\" and i == i and math.abs(i) ~= math.huge and i == math.floor(i) and i >= 1 and i <= #STEPS then", block, path)
            self.assertIn("awarded[i] = true", block, path)
            self.assertNotIn("if done then\n\t\t\tawarded[index] = true", block, path)


if __name__ == "__main__":
    unittest.main()
