"""NPC pass 17 round 06: TownFolk.start guards the Humanoid count IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round06(unittest.TestCase):

    def test_start_humanoid_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function TownFolk.start"):code.index("TownFolk.FOLK = FOLK")]
            block = start[start.index("local humans = 0"):]
            self.assertIn("local okHuman, isHuman = pcall(function()", block, path)
            self.assertIn('return d:IsA("Humanoid")', block, path)
            self.assertIn("if okHuman and isHuman then", block, path)


if __name__ == "__main__":
    unittest.main()
