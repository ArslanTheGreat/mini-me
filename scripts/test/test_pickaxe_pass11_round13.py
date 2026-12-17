"""Pass 11 round 13: MiningService.rearm clears DamageStage."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round13Test(unittest.TestCase):
    def test_rearm_clears_damage_stage(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function MiningService.rearm(model)"):code.index("function MiningService.remember(model)")]
        self.assertIn("model:SetAttribute('Stage', 0)", fn)
        self.assertIn("model:SetAttribute('DamageStage', 0)", fn)
        self.assertIn("model:SetAttribute('StageName', 'INTACT')", fn)
        self.assertLess(fn.index("model:SetAttribute('Stage', 0)"), fn.index("model:SetAttribute('DamageStage', 0)"))
        self.assertLess(fn.index("model:SetAttribute('DamageStage', 0)"), fn.index("model:SetAttribute('StageName', 'INTACT')"))


if __name__ == "__main__":
    unittest.main()
