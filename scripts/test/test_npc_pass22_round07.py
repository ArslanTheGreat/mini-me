"""NPC pass 22 round 07: TalkBox.watch guards the live HG_Talk lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round07(unittest.TestCase):
    def test_watch_live_lookup_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            watch = code[code.index("local function watch()"):code.index("remote = ReplicatedStorage:WaitForChild")]
            flat = " ".join(watch.split())
            self.assertIn('local okFind, live = pcall(function() local live = ReplicatedStorage:FindFirstChild("HG_Talk") return live end)', flat, path)
            self.assertIn("if not okFind then live = nil end", flat, path)
            self.assertIn('local live = ReplicatedStorage:FindFirstChild("HG_Talk")', watch, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
RS.FindFirstChild = function() error("bad remote find") end
heartbeat:Fire()
want(box.Visible == false, "closed box stays closed when the live remote lookup fails")
print("PASS NPC PASS22 R7")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS22 R7", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R7", out)


if __name__ == "__main__":
    unittest.main()
