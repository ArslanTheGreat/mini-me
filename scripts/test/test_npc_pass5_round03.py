"""NPC pass 5 round 03: unknown face style falls back to area"""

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


class NpcPass5Round03(unittest.TestCase):

    def test_face_style_sanitized(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local FACE_STYLES = { round = true, narrow = true, bright = true }", code, path)
            self.assertIn("FACE_STYLES[asked]", code, path)
        spec = r"""
local function make(id, area, face)
  return People.build({ id = id, name = id, role = "shop", area = area, face = face,
    skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
    trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
end
local function part(model, name)
  for _, d in ipairs(model:GetDescendants()) do
    if d.Name == name then return d end
  end
  return nil
end
local bad = make("bad", "forge", "angry")
want(bad:GetAttribute("PersonFace") == "narrow", "unknown face uses area forge narrow, got " .. tostring(bad:GetAttribute("PersonFace")))
want(math.abs(part(bad, "EyeLeft").Position.Y - 0.40) < 0.001, "unknown face draws narrow eyes")
local upper = make("upper", "shop", "BRIGHT")
want(upper:GetAttribute("PersonFace") == "bright", "upper-case style accepted, got " .. tostring(upper:GetAttribute("PersonFace")))
want(math.abs(part(upper, "Mouth").Position.Y - 0.64) < 0.001, "upper-case bright draws bright mouth")
local plain = make("plain", "town", "nope")
want(plain:GetAttribute("PersonFace") == "round", "town unknown face falls back to round")
print("PASS NPC PASS5 R3")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS5 R3", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R3", out)


if __name__ == "__main__":
    unittest.main()
