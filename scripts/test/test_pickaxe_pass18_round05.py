"""Pass 18 round 5: Pickaxe.fit refuses a scale factor that overflows to infinity."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round05Test(unittest.TestCase):
    def test_fit_rejects_infinite_scale_factor(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        fit = code[code.index("function Pickaxe.fit(tool)"):code.index("function Pickaxe.tierFor(pick)")]
        calc = "factor = PickaxeTiers.TARGET_STUDS / longest"
        guard = "if factor ~= factor or math.abs(factor) == math.huge then"
        self.assertIn(calc, fit)
        self.assertIn(guard, fit)
        self.assertLess(fit.index(calc), fit.index(guard))
        self.assertLess(fit.index(guard), fit.index("handle.Size = before * factor"))
        self.assertIn("return nil", fit[fit.index(guard):fit.index("handle.Size = before * factor")])


if __name__ == "__main__":
    unittest.main()
