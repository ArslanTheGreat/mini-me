"""Pass 8 round 17: seam resets clear DamageStage and rush seams start clean."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass8Round17Test(unittest.TestCase):
    def test_seam_resets_clear_damage_stage(self) -> None:
        service = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MiningService.luau").read_text(encoding="utf-8"))
        physical = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        rush = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau").read_text(encoding="utf-8"))
        regrow = service[service.index("function MiningService.regrow()"):service.index("function MiningService.remember(model)")]
        rock = physical[physical.index("local function ensureStarterRock(): boolean"):physical.index("PhysicalMining.ensureStarterRock = ensureStarterRock")]
        open_now = rush[rush.index("function SeamRush.openNow(forcedTier: string?)"):rush.index("local rock = model:FindFirstChild(\"Rush rock\")")]
        self.assertIn("model:SetAttribute('DamageStage', 0)", regrow)
        self.assertIn("setAttr(\"DamageStage\", 0)", rock)
        self.assertIn("model:SetAttribute(\"StageName\", \"INTACT\")", open_now)
        self.assertIn("model:SetAttribute(\"DamageStage\", 0)", open_now)
        self.assertIn("model:SetAttribute(\"LastHitPoints\", nil)", open_now)
        self.assertIn("oldCracks.Parent = nil", open_now)


if __name__ == "__main__":
    unittest.main()
