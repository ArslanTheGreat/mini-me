"""NPC pass 11 round 02: People.stand validates the home CFrame before storing it."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round02(unittest.TestCase):

    def test_stand_home_guard(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function People.stand"):code.index("function People.sit")]
            self.assertIn("local safeHome = nil", block, path)
            self.assertIn("local ok, look = pcall(function()", block, path)
            self.assertIn("return home.LookVector", block, path)
            self.assertIn("home = safeHome,", block, path)
            self.assertNotIn("home = home,", block, path)


if __name__ == "__main__":
    unittest.main()
