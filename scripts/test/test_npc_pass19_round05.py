"""NPC pass 19 round 05: People.turnBody guards the root CFrame read and Lerp write inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round05(unittest.TestCase):

    def test_turn_body_cframe_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function turnBody"):code.index("local function nearWalker")]
            self.assertIn("pcall(function()\n\t\t\troot.CFrame = root.CFrame:Lerp(target, math.clamp(dt * 4, 0, 1))\n\t\tend)", block, path)
            self.assertNotIn("if target then\n\t\troot.CFrame = root.CFrame:Lerp(target, math.clamp(dt * 4, 0, 1))\n\tend", block, path)


if __name__ == "__main__":
    unittest.main()
