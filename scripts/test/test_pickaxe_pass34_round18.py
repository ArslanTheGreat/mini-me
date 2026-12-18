"""Pass 34 round 18: PickaxeClient.refresh refuses a non-Instance character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round18Test(unittest.TestCase):
    def test_round_18_refresh_character(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function refresh()"):code.index("local watchedChar = nil")]
        guard = 'if typeof(char) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertIn("char = nil", fn[fn.index(guard):])
        self.assertLess(fn.index("local char = player.Character"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index('char:FindFirstChildOfClass("Humanoid")'))


if __name__ == "__main__":
    unittest.main()
