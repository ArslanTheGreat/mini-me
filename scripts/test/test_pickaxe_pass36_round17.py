"""Pass 36 round 17: ToolInput.watchCharacter refuses a non-Instance character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round17Test(unittest.TestCase):
    def test_round_17_watch_char(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/ToolInput.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function watchCharacter(char: Model?)"):code.index('player:GetAttributeChangedSignal("LanternOn")')]
        guard = 'if char ~= nil and typeof(char) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if watchedChar == char then"))
        block = fn[fn.index(guard):fn.index("if watchedChar == char then")]
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
