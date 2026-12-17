"""NPC pass 6 round 03: area face accent colour"""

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


class NpcPass6Round03(unittest.TestCase):

    def test_area_accent(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local AREA_ACCENT = {", code, path)
            self.assertIn("if cfg.accent == nil and cfg.hair == nil then", code, path)
            self.assertIn("cfg.accent = AREA_ACCENT[areaName] or shirt", code, path)
        spec = r"""
local model = People.build({ id = "f", name = "F", role = "smith", area = "forge",
  skin = Color3.fromRGB(214, 170, 134), lines = { "Hi." } })
local face = model:FindFirstChild("Head"):FindFirstChild("Face")
local mouth = face:FindFirstChild("Mouth")
local brow = face:FindFirstChild("BrowLeft")
want(mouth.BackgroundColor3.R == 140 and mouth.BackgroundColor3.G == 80 and mouth.BackgroundColor3.B == 66,
  "forge mouth uses area accent, got " .. tostring(mouth.BackgroundColor3.R))
want(brow.BackgroundColor3.R == 140 and brow.BackgroundColor3.G == 80 and brow.BackgroundColor3.B == 66,
  "forge brow uses area accent, got " .. tostring(brow.BackgroundColor3.R))
local explicit = People.build({ id = "e", name = "E", role = "smith", area = "forge",
  skin = Color3.fromRGB(214, 170, 134), accent = Color3.fromRGB(1, 2, 3), hair = Color3.fromRGB(4, 5, 6), lines = { "Hi." } })
local ef = explicit:FindFirstChild("Head"):FindFirstChild("Face")
want(ef:FindFirstChild("Mouth").BackgroundColor3.R == 1, "explicit accent wins")
want(ef:FindFirstChild("BrowLeft").BackgroundColor3.R == 4, "explicit hair wins")
print("PASS NPC PASS6 R3")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R3", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R3", out)


if __name__ == "__main__":
    unittest.main()
