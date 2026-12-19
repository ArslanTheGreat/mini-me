"""Pass 49 round 18: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function holders(player)"):code.index("local function retireExtra(player, id, keep)", code.index("local function holders(player)"))]
        guard = 'if char and typeof(char) ~= "Instance" then'
        read = 'if char then'
        self.assertIn(guard, fn)
        self.assertIn('char = nil', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
