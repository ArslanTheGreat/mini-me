"""NPC pass 19 round 03: People.blinkEyes guards the eye size write inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round03(unittest.TestCase):

    def test_blink_eye_size_write_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function blinkEyes"):code.index("local function faceOn")]
            self.assertIn("pcall(function()\n\t\t\t\teye.frame.Size = UDim2.fromScale(w, if shut then 0.02 else h)\n\t\t\tend)", block, path)
            self.assertNotIn("\t\t\teye.frame.Size = UDim2.fromScale(w, if shut then 0.02 else h)\n\t\tend", block, path)


if __name__ == "__main__":
    unittest.main()
