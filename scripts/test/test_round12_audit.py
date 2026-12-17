"""Round 12 audit guards: each moving part has one client owner.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
WORLD = CLIENT / "WorldMotionClient.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class Round12Audit(unittest.TestCase):
    def test_world_motion_client_skips_its_own_fx_and_plant_models(self) -> None:
        text = read(WORLD)
        for phrase in ("local function underPlantModel(part: Instance): boolean",
                       "local function inOwnFX(part: Instance): boolean",
                       "if inOwnFX(d) then\n\t\treturn\n\tend",
                       "and not underPlantModel(d) and want(\"wind\", d.Position) then",
                       'local PLANT_WORDS = { "tree", "bush", "vine", "grass", "fern", "hedge", "bloom", "shrub", "flower" }'):
            self.assertIn(phrase, text)

    def test_world_motion_client_leaves_creature_heads_to_creature_idle(self) -> None:
        text = read(WORLD)
        for phrase in ('local CREATURE_WORDS = { "bat", "moth", "beetle", "lion" }',
                       "local function isCreatureModel(model: Instance): boolean",
                       "and not isCreatureModel(d.Parent) and want(\"cast\", d.Position) then"):
            self.assertIn(phrase, text)
        self.assertNotIn('d:IsA("BasePart") and (d.Name == "Head" or d.Name == "Head ")', text,
                         "the old unrestricted Head branch is gone")

    def test_world_motion_keeps_plant_ownership(self) -> None:
        motion = read(CLIENT / "WorldMotion.luau")
        self.assertIn("entry.m:PivotTo(entry.base * CFrame.Angles(lean, 0, wave * entry.amp))", motion)
        self.assertIn("DescendantAdded:Connect(consider)", motion)
        creatures = read(CLIENT / "CreatureIdle.luau") + read(ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CreatureKinds.luau")
        for name in ("CaveBat", "LanternMoth", "RockBeetle", "Mundane_Lion"):
            self.assertIn(name, creatures)


if __name__ == "__main__":
    unittest.main()
