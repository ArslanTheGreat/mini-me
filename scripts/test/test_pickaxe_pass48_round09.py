"""Pass 48 round 09: PhysicalMining.popCore refuses malformed Config.coreChance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round09Test(unittest.TestCase):
    def test_round_09(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function popCore(seam: Model, player: Player, tier: string)"):code.index("function PhysicalMining.looseCore(player: Player, tier: string?)")]
        guard = 'if type(Config.coreChance) ~= "number" or Config.coreChance ~= Config.coreChance or math.abs(Config.coreChance) == math.huge or Config.coreChance < 0 or Config.coreChance > 1 then'
        read = "if not (def and def.guaranteedCore) and roll >= Config.coreChance then"
        self.assertIn(guard, fn)
        self.assertIn("Config.coreChance = 1 / 3", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
