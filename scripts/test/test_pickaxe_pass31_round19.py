"""Pass 31 round 19: MineLife.swingGap refuses a non-number Cooldown attribute."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass31Round19Test(unittest.TestCase):
    def test_round_19_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        start = code.index("local function swingGap(player: Player): number")
        fn = code[start:code.index("local gaps = Config.economy", start)]
        guard = 'if type(rawCooldown) ~= "number" and type(rawCooldown) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("rawCooldown = nil", fn)
        read = "local cooldown = tonumber(rawCooldown)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
