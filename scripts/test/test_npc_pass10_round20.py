"""NPC pass 10 round 20: TownFolk.start validates the look target coordinates."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round20(unittest.TestCase):

    def test_look_target_guard(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function TownFolk.start"):]
            self.assertIn("local safeLook = if type(cfg.look) == \"table\" then cfg.look else nil", start, path)
            self.assertIn("local lookX = safeLook and safeLook.X", start, path)
            self.assertIn("local lookZ = safeLook and safeLook.Z", start, path)
            self.assertIn('if type(lookX) ~= "number" or type(lookZ) ~= "number" or lookX ~= lookX or lookZ ~= lookZ', start, path)
            self.assertIn("lookX, lookZ = x - 1, z", start, path)
            self.assertIn("local look = CFrame.lookAt(spot, Vector3.new(lookX, floorY + 3.0, lookZ))", start, path)
            self.assertNotIn("CFrame.lookAt(spot, Vector3.new(cfg.look.X, floorY + 3.0, cfg.look.Z))", start, path)


if __name__ == "__main__":
    unittest.main()
