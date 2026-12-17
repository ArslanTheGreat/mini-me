"""NPC pass 7 round 03: hair colour alone keeps area mouth accent"""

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


class NpcPass7Round03(unittest.TestCase):

    def test_hair_only_accent(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("if cfg.accent == nil and cfg.hair ~= nil then", code, path)
            self.assertIn("cfg.accent = AREA_ACCENT[areaName] or shirt", code, path)
        spec = r"""
local model = People.build({ id = "bram", name = "Bram", role = "forge", area = "forge",
  skin = Color3.fromRGB(214, 170, 134), hair = Color3.fromRGB(4, 5, 6), lines = { "Hi." } })
local face = model:FindFirstChild("Head"):FindFirstChild("Face")
local mouth = face:FindFirstChild("Mouth")
local brow = face:FindFirstChild("BrowLeft")
want(mouth.BackgroundColor3.R == 140 and mouth.BackgroundColor3.G == 80 and mouth.BackgroundColor3.B == 66,
  "mouth uses area accent when only hair is set, got " .. tostring(mouth.BackgroundColor3.R))
want(brow.BackgroundColor3.R == 4 and brow.BackgroundColor3.G == 5 and brow.BackgroundColor3.B == 6,
  "brow still uses hair colour")
local explicit = People.build({ id = "e", name = "E", role = "forge", area = "forge",
  skin = Color3.fromRGB(214, 170, 134), accent = Color3.fromRGB(1, 2, 3), hair = Color3.fromRGB(4, 5, 6), lines = { "Hi." } })
local em = explicit:FindFirstChild("Head"):FindFirstChild("Face"):FindFirstChild("Mouth")
want(em.BackgroundColor3.R == 1, "explicit accent still wins")
print("PASS NPC PASS7 R3")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS7 R3", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R3", out)


if __name__ == "__main__":
    unittest.main()
