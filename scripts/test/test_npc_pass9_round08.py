"""NPC pass 9 round 08: People.build sanitizes slashes in talk lines."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round08(unittest.TestCase):

    def test_slash_in_line(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            build = code[code.index("function People.build"):code.index("local function rigOf")]
            self.assertIn('one = string.gsub(one, "/", "-")', build, path)
            self.assertIn('table.concat(lines, " / ")', build, path)
        spec = r"""
local model = People.build({ id = "marlow", name = "Marlow", role = "shop", area = "shop",
  lines = { "Rock and/or roll." } })
want(model ~= nil, "person builds")
local raw = model:GetAttribute("PersonLine")
want(raw == "Rock and-or roll.", "slash in a talk line is not a second line, got " .. tostring(raw))
print("PASS NPC PASS9 R8")
"""
        if H.luau_binary():
            code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec,
                                   "PASS NPC PASS9 R8", "return People")
            self.assertEqual(0, code, out)
            self.assertIn("PASS NPC PASS9 R8", out)


if __name__ == "__main__":
    unittest.main()
