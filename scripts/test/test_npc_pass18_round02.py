"""NPC pass 18 round 02: People.build guards the torso IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round02(unittest.TestCase):

    def test_build_torso_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            build = code[code.index("function People.build"):code.index("local function rigOf")]
            block = build[build.index('for _, name in ipairs({ "Head", "Left Arm", "Right Arm" }) do'):build.index('for _, name in ipairs({ "Left Leg", "Right Leg" }) do')]
            self.assertIn("local okTorso, isTorso = pcall(function()", block, path)
            self.assertIn('return torso:IsA("BasePart")', block, path)
            self.assertIn("if torso and okTorso and isTorso then", block, path)
            self.assertNotIn('if torso and torso:IsA("BasePart") then', block, path)


if __name__ == "__main__":
    unittest.main()
