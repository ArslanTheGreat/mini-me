"""Pass 8 round 15: PhysicalMining publishes DamageStage and cracks normalizes its stage."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round15Test(unittest.TestCase):
    def test_damage_stage_and_crack_progress(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        cracks = code[code.index("local function cracks(seam: Model"):code.index("local function breakSound")]
        strike = code[code.index("function PhysicalMining.strike"):code.index("local function ensureStarterRock")]
        self.assertIn("local n = tonumber(stage)", cracks)
        self.assertIn("stage = math.clamp(math.floor(n), 0, 3)", cracks)
        self.assertIn("seam:SetAttribute(\"Stage\", stage)", strike)
        self.assertIn("seam:SetAttribute(\"DamageStage\", stage)", strike)
        self.assertLess(strike.index("seam:SetAttribute(\"Stage\", stage)"), strike.index("seam:SetAttribute(\"DamageStage\", stage)"))


if __name__ == "__main__":
    unittest.main()
