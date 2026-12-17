"""World pass 1 round 15: VillageCavern.clearBedrock must not disable surface cliffs."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class VillageCavernBedrockGuardTest(unittest.TestCase):
    def test_clear_bedrock_only_clears_buried_mass(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            block = src[src.index("local function clearBedrock()"):src.index("local rng = Random.new")]
            self.assertIn("local SURFACE_CLIFF_TOP = -12", block)
            self.assertIn("local function buriedMass(d: BasePart): boolean", block)
            self.assertIn('HG_CliffFoundations = true', block)
            self.assertIn('HG_RimGeology = true', block)
            self.assertIn('if d:IsA("BasePart") and buriedMass(d) then', block)
            self.assertIn("if isCliff then", block)
            self.assertIn("if d.Position.Y >= SURFACE_CLIFF_TOP then", block)
            self.assertNotIn('d.Name:find("Bedrock") or d.Name:find("cliff")', block)

    def test_map_copy_matches_beta_on_the_guard(self) -> None:
        beta = read(BETA)
        bmap = read(MAP)
        guard = 'if d:IsA("BasePart") and buriedMass(d) then'
        self.assertIn(guard, beta)
        self.assertIn(guard, bmap)


if __name__ == "__main__":
    unittest.main()
