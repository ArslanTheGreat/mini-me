"""Pass 10 round 14: PhysicalMining.popCore and spawnCore reject a NaN or non-finite forced grade."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round14Test(unittest.TestCase):
    def test_forced_grade_rejects_non_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        pop = code[code.index("local function popCore(seam: Model, player: Player, tier: string)"):code.index("function PhysicalMining.looseCore")]
        shown_guard = 'if type(shown) == "number" and shown == shown and shown ~= math.huge and shown ~= -math.huge and shown >= 1 then'
        number_guard = 'if type(number) == "number" and number == number and number ~= math.huge and number ~= -math.huge and number >= 1 then'
        self.assertIn(shown_guard, pop)
        self.assertIn(number_guard, pop)
        self.assertLess(pop.index(shown_guard), pop.index("spawnCore(pivot"))
        self.assertIn('elseif row and type(forcedGrade) == "number" and forcedGrade == forcedGrade and forcedGrade ~= math.huge and forcedGrade ~= -math.huge and forcedGrade >= 1 then', code)
        self.assertNotIn('elseif row and forcedGrade then', code)


if __name__ == "__main__":
    unittest.main()
