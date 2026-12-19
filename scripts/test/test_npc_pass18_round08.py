"""NPC pass 18 round 08: People.animateIdle guards the root VectorToObjectSpace call inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round08(unittest.TestCase):

    def test_animate_idle_local_point_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("local okLocal, localPoint = pcall(function()", block, path)
            self.assertIn("return entry.root.CFrame:VectorToObjectSpace(offset)", block, path)
            self.assertIn("if not okLocal then", block, path)
            self.assertNotIn("local localPoint = entry.root.CFrame:VectorToObjectSpace(offset)", block, path)


if __name__ == "__main__":
    unittest.main()
