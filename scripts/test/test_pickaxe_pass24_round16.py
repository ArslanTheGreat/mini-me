"""Pass 24 round 16: Mining.coreRoll rejects a non-finite roll."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round16Test(unittest.TestCase):
    def test_core_roll_rejects_non_finite_roll(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.coreRoll(roll: number): boolean"):code.index("function Mining.oddsOneIn(tier: number): number")]
        read = "local r = tonumber(roll)"
        guard = "if not r or r ~= r or math.abs(r) == math.huge or r < 0 or r >= 1 then"
        no = "return false"
        done = "return r < Config.coreChance"
        for line in (read, guard, no, done):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertIn(no, fn[fn.index(guard):fn.index(done)])
        self.assertLess(fn.index(guard), fn.index(done))
        self.assertNotIn("return roll < Config.coreChance", fn)


if __name__ == "__main__":
    unittest.main()
