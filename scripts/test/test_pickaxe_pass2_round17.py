"""Pass 2 round 17: PickaxeClient.watch dedupes the same character and closes old connections."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau"


class PickaxePass2Round17Test(unittest.TestCase):
    def test_watch_tracks_one_character_and_connections(self) -> None:
        code = CLIENT.read_text(encoding="utf-8")
        self.assertIn("local watchedChar = nil", code)
        self.assertIn("local watchedConns = {}", code)
        watch = code[code.index("local function watch(char)"):code.index("if player.Character then\n\twatch(player.Character)")]
        self.assertIn("if watchedChar == char then", watch)
        self.assertIn("refresh()", watch)
        self.assertIn("for _, connection in ipairs(watchedConns) do", watch)
        self.assertIn("connection:Disconnect()", watch)
        self.assertIn("table.clear(watchedConns)", watch)
        self.assertIn("watchedChar = char", watch)
        self.assertIn("table.insert(watchedConns, char.ChildAdded:Connect(function(child)", watch)
        self.assertIn("table.insert(watchedConns, char.ChildRemoved:Connect(function(child)", watch)
        first_guard = watch.index("if watchedChar == char then")
        self.assertLess(first_guard, watch.index("char.ChildRemoved:Connect"))


if __name__ == "__main__":
    unittest.main()
