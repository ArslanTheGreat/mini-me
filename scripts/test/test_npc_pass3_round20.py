"""NPC pass 3 round 20: TalkBox ignores non-string lines"""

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


class NpcPass3Round20(unittest.TestCase):
    def test_non_string_lines_skipped(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('type(lines[index]) == "string"', code, path)
        src = H.text(H.BETA / "client" / "TalkBox.luau")
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { { bad = true }, "Hello." })
want(box.Visible == true, "box opens for the good line")
want(box:GetAttribute("TalkText") == "Hello.", "bad lines must be skipped, got " .. tostring(box:GetAttribute("TalkText")))
talkRemote.OnClientEvent:Fire("Marlow", { true, { bad = true } })
want(box.Visible == false, "a box with no string lines must hide")
print("PASS NPC PASS3 R20")
"""
        code, out = H.run_luau(H.talkbox_shim(), src, spec, "PASS NPC PASS3 R20", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS3 R20", out)


if __name__ == "__main__":
    unittest.main()
