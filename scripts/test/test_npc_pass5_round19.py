"""NPC pass 5 round 19: humanoid display name trimmed"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass5Round19(unittest.TestCase):

    def test_display_name_trimmed(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            build = code[code.index("function People.build"):code.index("local function rigOf")]
            self.assertIn("local shownName = trimmed(cfg.name)", build, path)
            self.assertIn("humanoid.DisplayName = if shownName and shownName ~= \"\" then shownName else idText", build, path)
        spec = r"""
local named = People.build({ id = "mica", name = "  Mica Vale  ", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
local blank = People.build({ id = "plain", name = "   ", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
want(named:FindFirstChildOfClass("Humanoid").DisplayName == "Mica Vale", "display name trimmed, got " .. tostring(named:FindFirstChildOfClass("Humanoid").DisplayName))
want(blank:FindFirstChildOfClass("Humanoid").DisplayName == "plain", "blank display name falls back to id")
print("PASS NPC PASS5 R19")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS5 R19", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R19", out)


if __name__ == "__main__":
    unittest.main()
