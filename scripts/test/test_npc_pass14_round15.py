"""NPC pass 14 round 15: Guidance.restore clamps a negative saved lastDust to 0"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round15(unittest.TestCase):

    def test_restore_last_dust_clamp(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function restore"):code.index("local function legacyKind")]
            self.assertIn("s.lastDust = math.max(0, finiteNumber(saved.lastDust, s.lastDust))", block, path)
            self.assertNotIn("s.lastDust = finiteNumber(saved.lastDust, s.lastDust)", block, path)


if __name__ == "__main__":
    unittest.main()
