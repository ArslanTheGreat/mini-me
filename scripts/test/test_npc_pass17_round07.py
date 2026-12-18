"""NPC pass 17 round 07: TownFolk.start guards the builtFolder.Parent read inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round07(unittest.TestCase):

    def test_start_builtfolder_parent_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function TownFolk.start"):code.index("local holder = workspace:FindFirstChild")]
            self.assertIn("if started and builtFolder then", start, path)
            self.assertIn("local okParent, alive = pcall(function()", start, path)
            self.assertIn("return builtFolder.Parent", start, path)
            self.assertIn("if okParent and alive then", start, path)
            self.assertNotIn("if started and builtFolder and builtFolder.Parent then", start, path)


if __name__ == "__main__":
    unittest.main()
