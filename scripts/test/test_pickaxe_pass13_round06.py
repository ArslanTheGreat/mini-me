"""Pass 13 round 6: PickaxeCarry.carryBasis rejects a head vector whose magnitude overflows."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round06Test(unittest.TestCase):
    def test_head_vector_magnitude_must_be_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        basis = code[code.index("local function carryBasis(): CFrame"):code.index("function PickaxeCarry.carryHandleCFrame")]
        self.assertIn("local headMag = if rawHead then rawHead.Magnitude else 0", basis)
        self.assertIn("isFiniteNumber(headMag)", basis)
        self.assertLess(basis.index("local headMag ="), basis.index("local headAxis ="))


if __name__ == "__main__":
    unittest.main()
