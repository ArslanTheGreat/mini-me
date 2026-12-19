"""NPC pass 10 round 16: Guidance.tick guards the root before the dark-tier check."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round16(unittest.TestCase):

    def test_dark_tier_root_guard(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            tick = code[code.index("local function tick"):code.index("function Guidance.report")]
            self.assertIn("local rootY = nil", tick, path)
            self.assertIn('if root and root:IsA("BasePart") then', tick, path)
            self.assertIn("rootY = pos.Y", tick, path)
            self.assertNotIn("if rootY and rootY < -55 then", tick, path)
            self.assertNotIn("(root :: BasePart).Position.Y < -55", tick, path)


if __name__ == "__main__":
    unittest.main()
