"""Pass 1 round 18: MineLifeClient tracks one character watcher and ignores a stale respawn timer."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round18Test(unittest.TestCase):
    def test_watcher_is_deduped_and_stale_character_ignored(self) -> None:
        code = strip_comments(CLIENT.read_text(encoding="utf-8"))
        self.assertIn("local watchedChar = nil", code)
        self.assertIn("local charConn = nil", code)
        watch = code[code.index("local function watchTools()"):code.index("watchTools()\nplayer.CharacterAdded")]
        self.assertIn("if watchedChar ~= ch then", watch)
        self.assertIn("charConn:Disconnect()", watch)
        self.assertIn("charConn = ch.ChildAdded:Connect", watch)
        added = code[code.index("player.CharacterAdded:Connect(function(char)"):]
        self.assertIn("task.wait(0.6)", added)
        self.assertIn("if player.Character ~= char then", added)
        self.assertIn("watchTools()", added)
        self.assertLess(added.index("if player.Character ~= char then"), added.index("watchTools()"))


if __name__ == "__main__":
    unittest.main()
