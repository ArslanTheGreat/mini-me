"""NPC pass 16 round 03: People.rigOf guards the joint IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round03(unittest.TestCase):

    def test_rigof_joint_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function rigOf"):code.index("People.place = place")]
            self.assertIn("local okJoint, isJoint = pcall(function()", block, path)
            self.assertIn('return joint:IsA("Motor6D")', block, path)
            self.assertIn("if okJoint and isJoint then", block, path)


if __name__ == "__main__":
    unittest.main()
