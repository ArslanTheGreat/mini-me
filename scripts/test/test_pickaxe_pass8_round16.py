"""Pass 8 round 16: MiningService prompt hits sanitize hits and publish DamageStage and LastHitPoints."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round16Test(unittest.TestCase):
    def test_prompt_hits_sanitize_and_publish(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local needed = model:GetAttribute('Hits') or 4"):code.index("local started = false")]
        self.assertIn("if type(needed) ~= 'number' or not (needed >= 1) then", fn)
        self.assertIn("needed = math.max(1, math.floor(needed))", fn)
        self.assertIn("local shared = tonumber(model:GetAttribute('MineStr'))", fn)
        self.assertIn("if not shared or not (shared >= 0) then", fn)
        self.assertIn("shared = math.floor(shared)", fn)
        self.assertIn("model:SetAttribute('LastHitPoints', 1)", fn)
        self.assertIn("model:SetAttribute('DamageStage', stage)", fn)
        self.assertLess(fn.index("shared = math.floor(shared)"), fn.index("if quiet then"))


if __name__ == "__main__":
    unittest.main()
