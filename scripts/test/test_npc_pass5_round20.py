"""NPC pass 5 round 20: PersonName and PersonRole whitespace trimmed"""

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


class NpcPass5Round20(unittest.TestCase):

    def test_name_role_trimmed(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            build = code[code.index("function People.build"):code.index("local function rigOf")]
            self.assertIn("local nameText = trimmed(cfg.name)", build, path)
            self.assertIn("local roleText = trimmed(cfg.role)", build, path)
        spec = r"""
local model = People.build({ id = "mica", name = "  Mica Vale  ", role = "  walker  ",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
want(model:GetAttribute("PersonName") == "Mica Vale", "name trimmed, got " .. tostring(model:GetAttribute("PersonName")))
want(model:GetAttribute("PersonRole") == "walker", "role trimmed, got " .. tostring(model:GetAttribute("PersonRole")))
local blank = People.build({ id = "plain", name = "   ", role = "   ",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
want(blank:GetAttribute("PersonName") == "plain", "blank name falls back to id")
want(blank:GetAttribute("PersonRole") == "idle", "blank role falls back to idle")
print("PASS NPC PASS5 R20")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS5 R20", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R20", out)


if __name__ == "__main__":
    unittest.main()
