"""Pass 28 round 12: PickaxeClient.watch refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function watch(char)"):code.index("if player.Character then")]
        guard = 'if typeof(char) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if watchedChar == char then"))
        block = fn[fn.index(guard):fn.index("if watchedChar == char then")]
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
