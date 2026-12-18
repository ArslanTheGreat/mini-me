"""NPC pass 21 round 19: TalkBox re-places an open box when the viewport changes"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round19(unittest.TestCase):
    def test_watch_replaces_on_viewport_change(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            watch = code[code.index("local function watch()"):code.index('remote = ReplicatedStorage:WaitForChild("HG_Talk"')]
            self.assertIn("place()", watch, path)
            self.assertLess(watch.index("place()"), watch.index("local vp = viewport()"), path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Tools, lanterns and a fair price in Shards." })
want(box:GetAttribute("TalkRect") == "12,402,296,110", "default talk rect, got " .. tostring(box:GetAttribute("TalkRect")))
workspace.CurrentCamera.ViewportSize = Vector2.new(320, 400)
heartbeat:Fire()
want(box:GetAttribute("TalkRect") == "12,234,296,110", "talk box re-placed on a shorter viewport, got " .. tostring(box:GetAttribute("TalkRect")))
print("PASS NPC PASS21 R19")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS21 R19", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R19", out)


if __name__ == "__main__":
    unittest.main()
