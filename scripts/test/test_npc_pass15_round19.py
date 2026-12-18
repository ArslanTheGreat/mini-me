"""NPC pass 15 round 19: Guidance.sweepCheck guards fallback node IsA inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round19(unittest.TestCase):

    def test_sweep_fallback_isa(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("if not gotAll then"):code.index("for tier, count in pairs(total)")]
            self.assertIn("local okM, isModel = pcall(function()", block, path)
            self.assertIn('return m:IsA("Model")', block, path)
            self.assertIn('if okM and isModel and m:GetAttribute("Cavern") then', block, path)


if __name__ == "__main__":
    unittest.main()
