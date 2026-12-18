"""Pass 48 round 10: PhysicalMining.popCore refuses malformed Config.gradeNames."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function popCore(seam: Model, player: Player, tier: string)"):code.index("function PhysicalMining.looseCore(player: Player, tier: string?)")]
        guard = 'if type(Config.gradeNames) ~= "table" or #Config.gradeNames < 1 then'
        read = "math.clamp(math.floor(shown), 1, #Config.gradeNames)"
        self.assertIn(guard, fn)
        self.assertIn('Config.gradeNames = { "I", "II", "III", "IV", "V" }', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
