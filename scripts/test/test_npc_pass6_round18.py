"""NPC pass 6 round 18: People invalid face colours fall back"""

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


class NpcPass6Round18(unittest.TestCase):

    def test_invalid_face_colours(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("if not validColour(cfg.accent) then", code, path)
            self.assertIn("if not validColour(cfg.hair) then", code, path)
            self.assertIn("cfg.accent = AREA_ACCENT[areaName] or shirt", code, path)
            self.assertIn("faceOn(head, cfg.accent or cfg.hair or shirt, cfg.hair or cfg.accent or shirt, faceStyle)", code, path)
        spec = r"""
local model = People.build({ id = "bad", name = "Bad", role = "smith", area = "forge",
  skin = Color3.fromRGB(214, 170, 134), shirt = Color3.fromRGB(104, 84, 78),
  trousers = Color3.fromRGB(54, 50, 48), accent = "red", hair = 42, lines = { "Hi." } })
local face = model:FindFirstChild("Head"):FindFirstChild("Face")
local mouth = face:FindFirstChild("Mouth")
local brow = face:FindFirstChild("BrowLeft")
want(type(mouth.BackgroundColor3) == "table" and mouth.BackgroundColor3.R == 140 and mouth.BackgroundColor3.G == 80,
  "invalid accent falls back to forge accent")
want(type(brow.BackgroundColor3) == "table" and brow.BackgroundColor3.R == 140,
  "invalid hair falls back to forge accent")
print("PASS NPC PASS6 R18")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R18", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R18", out)


if __name__ == "__main__":
    unittest.main()
