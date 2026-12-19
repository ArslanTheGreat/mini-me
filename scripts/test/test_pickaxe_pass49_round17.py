"""Pass 49 round 17: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function ToolOwn.sync(player): string"):code.index("function ToolOwn.equipped(player, id)", code.index("function ToolOwn.sync(player): string"))]
        guard = 'if type(Tools.IDS) ~= "table" then'
        read = 'for _, id in ipairs(Tools.IDS) do'
        self.assertIn(guard, fn)
        self.assertIn('Tools.IDS = {}', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
