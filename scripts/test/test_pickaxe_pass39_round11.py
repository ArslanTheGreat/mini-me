"""Pass 39 round 11: ToolUse bandage job refuses a non-Instance character.

New in pass 39: health and MaxHealth were guarded; a non-Instance player.Character still reached FindFirstChildOfClass.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round11Test(unittest.TestCase):
    def test_round_11_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("bandage = function(player, _tool)"):code.index("pickaxe = function(player, _tool)")]
        read = "local char = player.Character"
        guard = 'if char and typeof(char) ~= "Instance" then'
        reset = "char = nil"
        use = 'local hum = char and char:FindFirstChildOfClass("Humanoid")'
        for line in (read, guard, reset, use):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(use))


if __name__ == "__main__":
    unittest.main()
