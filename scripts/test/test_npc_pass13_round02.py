"""NPC pass 13 round 02: People.place checks foot size and feet position are finite"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round02(unittest.TestCase):

    def test_place_foot_finite(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function place"):code.index("local function untrack")]
            self.assertIn("local sizeY = foot.Size and foot.Size.Y", block, path)
            self.assertIn("if finite(sizeY) and finite(foot.Position.Y) then", block, path)
            self.assertIn("local feetY = foot.Position.Y - sizeY / 2", block, path)
            self.assertNotIn("local feetY = foot.Position.Y - foot.Size.Y / 2", block, path)


if __name__ == "__main__":
    unittest.main()
