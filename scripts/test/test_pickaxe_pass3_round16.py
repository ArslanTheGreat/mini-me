"""Pass 3 round 16: PickaxeClient drops old character watchers on CharacterRemoving."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round16Test(unittest.TestCase):
    def test_character_removing_disconnects_watchers(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau").read_text(encoding="utf-8"))
        rem = code[code.index("player.CharacterRemoving:Connect(function()"):code.index('player:GetAttributeChangedSignal("BETA_Pick")')]
        self.assertIn("notice.Visible = false", rem)
        self.assertIn("for _, connection in ipairs(watchedConns) do", rem)
        self.assertIn("connection:Disconnect()", rem)
        self.assertIn("table.clear(watchedConns)", rem)
        self.assertIn("watchedChar = nil", rem)


if __name__ == "__main__":
    unittest.main()
