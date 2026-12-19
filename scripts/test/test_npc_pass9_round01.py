"""NPC pass 9 round 01: People.build does not mutate the caller's cfg table."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round01(unittest.TestCase):

    def test_build_keeps_caller_cfg(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            build = code[code.index("function People.build"):code.index("local function rigOf")]
            self.assertNotIn("cfg.id = idText", build, path)
            self.assertNotIn("cfg.accent = nil", build, path)
            self.assertNotIn("cfg.hair = nil", build, path)
            self.assertIn("local accent = cfg.accent", build, path)
            self.assertIn("local hair = cfg.hair", build, path)
            self.assertIn('model.Name = "Person_" .. idText', build, path)
            self.assertIn('model:SetAttribute("PersonId", idText)', build, path)
        spec = r"""
local cfg = { id = "  mica  ", name = "Mica", role = "walk", area = "forge",
  accent = "bad", hair = Color3.fromRGB(10, 20, 30),
  lines = { "Hello." } }
local model = People.build(cfg)
want(model ~= nil, "person builds")
want(cfg.id == "  mica  ", "caller id is not rewritten, got " .. tostring(cfg.id))
want(cfg.accent == "bad", "caller accent is not rewritten, got " .. tostring(cfg.accent))
want(type(cfg.hair) == "table", "caller hair stays a colour")
want(model.Name == "Person_mica", "model still uses trimmed id")
want(model:GetAttribute("PersonId") == "mica", "PersonId still trimmed")
print("PASS NPC PASS9 R1")
"""
        if H.luau_binary():
            code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec,
                                   "PASS NPC PASS9 R1", "return People")
            self.assertEqual(0, code, out)
            self.assertIn("PASS NPC PASS9 R1", out)


if __name__ == "__main__":
    unittest.main()
