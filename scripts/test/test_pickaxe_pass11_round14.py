"""Pass 11 round 14: PickaxeJuiceClient.poolIntact checks number billboard and label."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round14Test(unittest.TestCase):
    def test_juice_pool_rebuilds_missing_billboard_and_label(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function poolIntact(): boolean"):code.index("local function ensurePool()")]
        self.assertIn("if not slot.billboard or not slot.billboard.Parent or not slot.label or not slot.label.Parent then", fn)
        self.assertLess(fn.index("for _, slot in ipairs(hitPool.numbers) do"), fn.index("if not slot.billboard"))
        self.assertLess(fn.index("if not slot.billboard"), fn.index("return true"))


if __name__ == "__main__":
    unittest.main()
