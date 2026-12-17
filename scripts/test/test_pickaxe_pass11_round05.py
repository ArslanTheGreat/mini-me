"""Pass 11 round 5: Pickaxe.fit rejects non-finite handle size."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round05Test(unittest.TestCase):
    def test_fit_rejects_non_finite_handle_size(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        fit = code[code.index("function Pickaxe.fit(tool)"):code.index("function Pickaxe.tierFor(pick)")]
        self.assertIn("if longest <= 0 then", fit)
        self.assertIn("if longest ~= longest or longest == math.huge then", fit)
        self.assertLess(fit.index("if longest ~= longest or longest == math.huge then"), fit.index("local factor = 1"))


if __name__ == "__main__":
    unittest.main()
