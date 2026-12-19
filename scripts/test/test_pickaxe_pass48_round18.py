"""Pass 48 round 18: ToolOwn.equip refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function ToolOwn.equip(player, id): string"):code.index("local started = false")]
        guard = 'if char ~= nil and typeof(char) ~= "Instance" then'
        read = 'local humanoid = char and char:FindFirstChildOfClass("Humanoid")'
        self.assertIn(guard, fn)
        self.assertIn("char = nil", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index("local char = player.Character"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
