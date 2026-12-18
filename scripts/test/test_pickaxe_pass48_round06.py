"""Pass 48 round 06: Mining.coreRoll refuses malformed coreChance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.coreRoll(roll: number): boolean"):code.index("function Mining.oddsOneIn(tier: number): number")]
        guard = 'if type(Config.coreChance) ~= "number" or Config.coreChance ~= Config.coreChance or math.abs(Config.coreChance) == math.huge or Config.coreChance < 0 or Config.coreChance > 1 then'
        read = "return r < Config.coreChance"
        self.assertIn(guard, fn)
        self.assertIn("return false", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
