"""NPC pass 19 round 19: DeepWell.pulse guards the beam IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round19(unittest.TestCase):

    def test_pulse_beam_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function DeepWell.pulse"):code.index("function DeepWell.cheer")]
            self.assertIn("local okBeam, isBeam = pcall(function()", block, path)
            self.assertIn('return beam:IsA("BasePart")', block, path)
            self.assertIn("if okBeam and isBeam then", block, path)
            self.assertNotIn('if beam and beam:IsA("BasePart") then', block, path)


if __name__ == "__main__":
    unittest.main()
