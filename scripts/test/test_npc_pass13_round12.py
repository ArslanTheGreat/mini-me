"""NPC pass 13 round 12: Guidance.sweepCheck rejects non-Instance seam entries before IsA"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round12(unittest.TestCase):

    def test_sweep_entry_instance(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function sweepCheck"):code.index("local function payDaily")]
            self.assertIn('if typeof(m) ~= "Instance" then', block, path)
            self.assertLess(block.index('if typeof(m) ~= "Instance" then'), block.index('not m:IsA("Model")'), path)
            self.assertIn("if seen[m] or not m:IsA(\"Model\") then", block, path)
            self.assertNotIn("if not m or seen[m] or not m:IsA(\"Model\") then", block, path)


if __name__ == "__main__":
    unittest.main()
