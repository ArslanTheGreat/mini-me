"""NPC pass 7 round 17: TalkBox long speaker name is shortened cleanly"""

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


class NpcPass7Round17(unittest.TestCase):

    def test_long_name(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local MAX_NAME = 18", code, path)
            self.assertIn("local function shortName", code, path)
            self.assertIn("shownName = shortName(name)", code, path)
        spec = r"""
local long = "Averylongnamewithoutspaces12345"
talkRemote.OnClientEvent:Fire(long, { "Hello." })
local expect = string.upper(string.sub(long, 1, 15)) .. "..."
want(who.Text == expect, "long speaker name clipped cleanly, got " .. tostring(who.Text))
want(#who.Text <= 18, "speaker name stays inside the 18 letter cap")
want(string.sub(who.Text, -3) == "...", "speaker name ends with three dots")
talkRemote.OnClientEvent:Fire("Marlow", { "Hello." })
want(who.Text == "MARLOW", "normal speaker name unchanged")
print("PASS NPC PASS7 R17")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS7 R17", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R17", out)


if __name__ == "__main__":
    unittest.main()
