"""NPC pass 2 round 16: an empty or whitespace speaker name falls back to VILLAGER, not ITEM."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round16(unittest.TestCase):
    def test_empty_name_falls_back_to_villager(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('if shownName == "" then', code, path)
            self.assertIn('shownName = "Villager"', code, path)
            self.assertIn("who.Text = string.upper(HudLayout.displayName(shownName))", code, path)
        src = H.text(H.BETA / "client" / "TalkBox.luau")
        spec = r"""
talkRemote.OnClientEvent:Fire("", { "Tools, lanterns and a fair price in Shards." })
want(box.Visible == true, "box opens")
want(who.Text == "VILLAGER", "empty speaker falls back to VILLAGER, got " .. tostring(who.Text))
talkRemote.OnClientEvent:Fire("   ", { "Hello." })
want(who.Text == "VILLAGER", "whitespace speaker falls back to VILLAGER, got " .. tostring(who.Text))
print("PASS NPC PASS2 R16")
"""
        code_run, out = H.run_luau(H.talkbox_shim(), src, spec, "PASS NPC PASS2 R16", "return TalkBox")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R16", out)


if __name__ == "__main__":
    unittest.main()
