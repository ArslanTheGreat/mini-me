"""NPC pass 13 round 14: Guidance.payDaily ignores a non-finite beforeDust"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round14(unittest.TestCase):

    def test_paydaily_before_dust(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function payDaily"):code.index("local function attach")]
            self.assertIn("local beforeDust = tonumber(player:GetAttribute(DUST_ATTR)) or s.lastDust or 0", block, path)
            self.assertIn("if not finiteNumber(beforeDust, nil) then", block, path)
            self.assertIn("beforeDust = finiteNumber(s.lastDust, 0)", block, path)


if __name__ == "__main__":
    unittest.main()
