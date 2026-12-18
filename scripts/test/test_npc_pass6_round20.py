"""NPC pass 6 round 20: People id whitespace trimmed and rejected"""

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


class NpcPass6Round20(unittest.TestCase):

    def test_id_trimmed(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            build = code[code.index("function People.build"):code.index("local function rigOf")]
            self.assertIn('local idText = trimmed(cfg.id) or ""', build, path)
            self.assertIn('if idText == "" then', build, path)
            self.assertIn('model.Name = "Person_" .. idText', build, path)
        spec = r"""
local blank = People.build({ id = "   ", name = "Blank", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
want(blank == nil, "whitespace-only id must be refused")
local model = People.build({ id = "  mica  ", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
want(model ~= nil, "padded id builds")
want(model.Name == "Person_mica", "model name uses trimmed id, got " .. tostring(model.Name))
want(model:GetAttribute("PersonId") == "mica", "PersonId trimmed, got " .. tostring(model:GetAttribute("PersonId")))
want(model:GetAttribute("PersonName") == "mica", "name falls back to trimmed id")
want(model:FindFirstChildOfClass("Humanoid").DisplayName == "mica", "display name falls back to trimmed id")
print("PASS NPC PASS6 R20")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R20", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R20", out)


if __name__ == "__main__":
    unittest.main()
