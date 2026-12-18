"""Pass 39 round 12: ToolUse.onUse refuses a non-Instance character.

New in pass 39: onUse guarded Health values but still walked a non-Instance player.Character for a Humanoid.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onUse(player, id)"):code.index("function ToolUse.start()")]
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
