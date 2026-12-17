"""Pass 12 round 20: PickaxeCarry.ensureBound retries a failed render bind."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round20Test(unittest.TestCase):
    def test_ensure_bound_retries_failed_bind(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensureBound()"):code.index("function PickaxeCarry.attach")]
        self.assertIn("local ok = pcall(function()", fn)
        self.assertIn("RunService:BindToRenderStep(PickaxeCarry.RENDER_NAME, PickaxeCarry.RENDER_PRIORITY, frame)", fn)
        self.assertIn("if not ok then", fn)
        self.assertIn("bound = false", fn)
        self.assertLess(fn.index("local ok = pcall(function()"), fn.index("if not ok then"))


if __name__ == "__main__":
    unittest.main()
