"""NPC pass 17 round 18: DeepWell.pulse guards the ring stone IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round18(unittest.TestCase):

    def test_pulse_ring_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function DeepWell.pulse"):code.index("function DeepWell.cheer")]
            self.assertIn("local okChild, isPart = pcall(function()", block, path)
            self.assertIn('return child:IsA("BasePart")', block, path)
            self.assertIn('if child.Name == "Ring stone" and okChild and isPart then', block, path)
            self.assertNotIn('if child.Name == "Ring stone" and child:IsA("BasePart") then', block, path)


if __name__ == "__main__":
    unittest.main()
