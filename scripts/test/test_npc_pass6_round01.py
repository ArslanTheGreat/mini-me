"""NPC pass 6 round 01: area tag lowercased"""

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


class NpcPass6Round01(unittest.TestCase):

    def test_area_lowercase(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("areaName = string.lower(areaName)", code, path)
            self.assertIn('if type(cfg.area) == "string" then trimmed(cfg.area)', code, path)
        spec = r"""
local model = People.build({ id = "cap", name = "Cap", role = "smith", area = "  Forge  ",
  skin = Color3.fromRGB(214, 170, 134), lines = { "Hi." } })
want(model:GetAttribute("PersonArea") == "forge", "area lowercased, got " .. tostring(model:GetAttribute("PersonArea")))
want(model:GetAttribute("PersonFace") == "narrow", "lowercased forge gets narrow face")
want(CAPTURED_DESC.TorsoColor.R == 104 and CAPTURED_DESC.TorsoColor.G == 84, "lowercased forge gets forge clothes")
print("PASS NPC PASS6 R1")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R1", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R1", out)


if __name__ == "__main__":
    unittest.main()
