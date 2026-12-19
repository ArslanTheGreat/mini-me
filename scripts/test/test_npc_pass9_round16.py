"""NPC pass 9 round 16: TalkBox.short drops a long punctuation-only cut."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round16(unittest.TestCase):

    def test_long_punctuation_cut(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            short = code[code.index("local function short"):code.index("local function shortName")]
            self.assertIn('if cut == "" then', short, path)
            self.assertIn('one = ""', short, path)
            self.assertIn('elseif string.match(cut, "[%.%!%?]$") then', short, path)
        spec = r"""
local longBad = string.rep(",", 50) .. "Tail."
talkRemote.OnClientEvent:Fire("Marlow", { longBad, "Second." })
want(box.Visible == true, "box opens")
want(box:GetAttribute("TalkLines") == 1, "bad long line dropped, got " .. tostring(box:GetAttribute("TalkLines")))
want(box:GetAttribute("TalkText") == "Second.", "only the second line shows, got " .. tostring(box:GetAttribute("TalkText")))
print("PASS NPC PASS9 R16")
"""
        if H.luau_binary():
            code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec,
                                   "PASS NPC PASS9 R16", "return TalkBox")
            self.assertEqual(0, code, out)
            self.assertIn("PASS NPC PASS9 R16", out)


if __name__ == "__main__":
    unittest.main()
