"""Pass 49 round 16: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function toolName(id, player)"):code.index("local function pickaxeRecord(tier)", code.index("local function toolName(id, player)"))]
        guard = 'if type(tier) ~= "table" or type(tier.name) ~= "string" then'
        read = 'return tier.name'
        self.assertIn(guard, fn)
        self.assertIn('return "HG_Tool_pickaxe"', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index('local tier = PickaxeTiers.forPick'), fn.index(read))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
