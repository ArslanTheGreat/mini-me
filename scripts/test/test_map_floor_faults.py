"""Map real-fault floor and seam fixes: failing tests written before the source fixes.

Faults:
1. FindGround scanned with a ray that ignores CanCollide, so a non-colliding seam shard looked like floor and the
   seam ledge was skipped; when added, its top sat below the floor.
2. SeamFloor scanned the same way, put the floor 0.8 studs above the real floor and left colliding decorative
   steps/lips in the walkway.
3. VillageCavern seam cores and face/shard/crack decoration could be hit by rays or collide, surface seams sank
   into the ground, and sleepers/rails/ore heap/arena inset/rim were colliding decoration on top of the floor.
4. FloorPatch and HoleGrid scans ignored CanCollide and their new floor slabs had CanQuery=false, so later floor
   checks and rays missed them.
5. PhysicalMining.popCore sent the CorePop spark at the seam pivot inside the rock instead of the core landing
   point outside the rock.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"
MAP = ROOT / "projects" / "hidden-gems" / "Server"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class FindGroundFaultTests(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(BETA / "FindGround.luau")

    def test_ground_rays_respect_cancollide(self) -> None:
        self.assertIn("params.RespectCanCollide = true", self.src)
        self.assertIn("local function floorParams", self.src)

    def test_seam_ray_excludes_seam_model_and_uses_floor_y(self) -> None:
        self.assertIn("floorParams({ seam.Parent })", self.src)
        self.assertIn('local attr = seam.Parent and seam.Parent:GetAttribute("FloorY")', self.src)
        self.assertIn("workspace:Raycast(Vector3.new(seam.Position.X, floorTop + 2, seam.Position.Z), Vector3.new(0, -8, 0), seamParams)", self.src)

    def test_seam_ledge_is_flush_and_queryable(self) -> None:
        self.assertIn("ledge.CFrame = CFrame.new(seam.Position.X, floorTop - 0.8, seam.Position.Z)", self.src)
        self.assertIn("ledge.CanQuery = true", self.src)
        self.assertNotIn("CFrame.new(seam.Position.X, seam.Position.Y - 6, seam.Position.Z)", self.src)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class SeamFloorFaultTests(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(BETA / "SeamFloor.luau")

    def test_seam_floor_uses_collidable_floor_y_or_respecting_ray(self) -> None:
        self.assertIn("params.RespectCanCollide = true", self.src)
        self.assertIn('local attr = seam.Parent and seam.Parent:GetAttribute("FloorY")', self.src)
        self.assertIn("workspace:Raycast(Vector3.new(seamPos.X - 2, seamPos.Y + 2, seamPos.Z), Vector3.new(0, -30, 0), params)", self.src)

    def test_seam_floor_top_is_flush_with_the_real_floor(self) -> None:
        self.assertIn('part("Seam floor", CFrame.new(cx, floorTop - 1.0, cz), Vector3.new(26, 2, 26)', self.src)
        self.assertIn("floorTop - 1.0", self.src)
        self.assertNotIn("CFrame.new(cx, floorY, cz)", self.src)

    def test_existing_floor_skips_duplicate_colliding_slab(self) -> None:
        self.assertIn("if existing and math.abs(existing - floorTop) <= 1.0 then", self.src)
        self.assertIn("no extra slab needed", self.src)

    def test_decorative_steps_and_lips_do_not_collide_and_floor_is_queryable(self) -> None:
        self.assertIn("local function part(name, cf, size, colour, mat, parent, collide)", self.src)
        self.assertIn("p.CanQuery = collide ~= false", self.src)
        self.assertIn("Vector3.new(26, 2, 26), P.slate, M.slate, folder, true)", self.src)
        self.assertIn("Vector3.new(9, 0.4, 9), P.stone, M.stone, folder, false)", self.src)
        self.assertIn('"Seam step " .. i, CFrame.new(cx + 14 - i * 3.5, floorTop + i * 0.9 - 0.1, cz), Vector3.new(4, 0.3, 5), P.plank, M.wood, folder, false', self.src)
        self.assertIn('"Seam lip", CFrame.new(cx + off.X, floorTop + 0.7, cz + off.Z), Vector3.new(26, 1.4, 1), P.stone, M.stone, folder, false', self.src)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class VillageCavernFaultTests(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(BETA / "VillageCavern.luau")

    def test_seam_core_and_decor_do_not_collide_or_query(self) -> None:
        self.assertIn(
            'local core = part(model, "Core", Vector3.new(1.1, 2.6, 1.1), cf * CFrame.new(0, 1.5, 1.5), tier.seamColor, Enum.Material.Neon, { Transparency = 0.1, CanCollide = false, CanQuery = false, CanTouch = false })',
            self.src,
        )
        self.assertIn("face.CanCollide = false\n\tface.CanQuery = false\n\tface.CanTouch = false", self.src)
        self.assertIn("shardPart.CanCollide = false\n\t\t\tshardPart.CanQuery = false\n\t\t\tshardPart.CanTouch = false", self.src)
        self.assertIn("crack.CanCollide = false\n\t\tcrack.CanQuery = false\n\t\tcrack.CanTouch = false", self.src)

    def test_seams_publish_floor_y_and_surface_seams_stay_out_of_ground(self) -> None:
        self.assertIn('model:SetAttribute("FloorY", tier.floor)', self.src)
        self.assertIn("CFrame.new(ground + Vector3.new(0, 3.4, 0))", self.src)
        self.assertIn('seamModel:SetAttribute("FloorY", ground.Y)', self.src)
        self.assertIn('part(seamModel, "Base rock", Vector3.new(5.4, 2, 5.4)', self.src)

    def test_sleepers_rails_and_ore_heap_are_non_colliding_decoration(self) -> None:
        for needle in (
            'part(model, "Rail", Vector3.new(0.35, 0.35, length - 8), CFrame.new(x + side * railX, y + 0.7, zc), IRON, Enum.Material.Metal, { CanCollide = false, CanQuery = false, CanTouch = false })',
            'part(model, "Sleeper", Vector3.new(11, 0.3, 1), CFrame.new(x, y + 0.15, z), PLANK, Enum.Material.WoodPlanks, { CanCollide = false, CanQuery = false, CanTouch = false })',
            'part(cart, "Ore heap", Vector3.new(6.4, 1.6, 3.4), CFrame.new(x, y + 2.4, tier.z0 + 20), tier.seamColor, Enum.Material.Slate, { Transparency = 0.1, CanCollide = false, CanQuery = false, CanTouch = false })',
        ):
            self.assertIn(needle, self.src)

    def test_arena_inset_and_rim_are_decoration_not_second_floor_slabs(self) -> None:
        self.assertIn(
            'part(model, "Arena inset", Vector3.new(20, 0.62, 20), CFrame.new(x, y + 0.32, stageZ), Color3.fromRGB(132, 136, 142), Enum.Material.Cobblestone, { CanCollide = false, CanQuery = false, CanTouch = false })',
            self.src,
        )
        self.assertIn(
            'part(model, "Arena rim", Vector3.new(24, 0.66, 0.5), CFrame.new(x, y + 0.34, stageZ + edge * 12), Color3.fromRGB(110, 92, 160), Enum.Material.Glass, { Transparency = 0.55, CanCollide = false, CanQuery = false, CanTouch = false })',
            self.src,
        )
        self.assertIn(
            'part(model, "Arena rim", Vector3.new(0.5, 0.66, 24), CFrame.new(x + edge * 12, y + 0.34, stageZ), Color3.fromRGB(110, 92, 160), Enum.Material.Glass, { Transparency = 0.55, CanCollide = false, CanQuery = false, CanTouch = false })',
            self.src,
        )


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class FloorPatchFaultTests(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(BETA / "FloorPatch.luau")

    def test_ground_check_respects_cancollide(self) -> None:
        self.assertIn("params.RespectCanCollide = true", self.src)
        self.assertIn("workspace:Raycast(at + Vector3.new(0, 8, 0), Vector3.new(0, -(8 + reach), 0), FLOOR_RAY)", self.src)

    def test_slabs_are_queryable_and_collide(self) -> None:
        self.assertIn("p.CanCollide = true", self.src)
        self.assertIn("p.CanQuery = true", self.src)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class HoleGridFaultTests(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(BETA / "HoleGrid.luau")

    def test_hole_scans_respect_cancollide(self) -> None:
        self.assertIn("params.RespectCanCollide = true", self.src)
        self.assertIn("workspace:Raycast(at + Vector3.new(0, 4, 0), Vector3.new(0, -16, 0), GRID_RAY)", self.src)
        self.assertIn("workspace:Raycast(at + Vector3.new(0, 4, 0), Vector3.new(0, -16, 0), GRID_RAY)", self.src)

    def test_slabs_are_queryable_and_collide(self) -> None:
        self.assertIn("p.CanCollide = true", self.src)
        self.assertIn("p.CanQuery = true", self.src)
        self.assertIn("p.CanTouch = false", self.src)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class CorePopSparkFaultTests(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(BETA / "PhysicalMining.luau")
        self.pop = self.src[self.src.index("local function popCore"):self.src.index("-- Play hook: reveal one loose core")]

    def test_pop_point_is_the_core_landing_point_not_the_rock_pivot(self) -> None:
        self.assertIn("local popAt = pivot * CFrame.new(0, 2.1, 2.6)", self.pop)
        self.assertIn("pop:FireAllClients(popAt.Position, RANK[TIER_RANK[tier] or \"C\"])", self.pop)
        self.assertNotIn("pop:FireAllClients(pivot.Position", self.pop)

    def test_pop_point_clears_the_rock_face_for_the_starter_rock(self) -> None:
        m = re.search(r"local popAt = pivot \* CFrame\.new\(([-\d.]+), ([-\d.]+), ([-\d.]+)\)", self.pop)
        self.assertIsNotNone(m)
        x, y, z = (float(v) for v in m.groups())
        # The core starts 0.5, 1.2 from the pivot and tweens another 1.6, 1.4, so the landing point is 2.1, 2.6.
        self.assertAlmostEqual(y, 2.1)
        self.assertAlmostEqual(z, 2.6)
        self.assertGreater(math_hypot(x, y, z), 3.0)

    def test_core_still_spawns_at_the_existing_offset_for_other_specs(self) -> None:
        self.assertIn("spawnCore(pivot * CFrame.new(0, 0.5, 1.2), player, tier, forced)", self.pop)


def math_hypot(x: float, y: float, z: float) -> float:
    return (x * x + y * y + z * z) ** 0.5


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapCopyParityFaultTests(unittest.TestCase):
    def test_floor_fixes_are_in_the_hl_lm_copies(self) -> None:
        for name, needles in {
            "FindGround.luau": ("params.RespectCanCollide = true", "floorTop - 0.8"),
            "SeamFloor.luau": ("params.RespectCanCollide = true", "floorTop - 1.0"),
            "FloorPatch.luau": ("p.CanQuery = true", "params.RespectCanCollide = true"),
            "HoleGrid.luau": ("p.CanQuery = true", "params.RespectCanCollide = true"),
            "VillageCavern.luau": ("CanCollide = false, CanQuery = false, CanTouch = false", 'model:SetAttribute("FloorY", tier.floor)'),
            "PhysicalMining.luau": ("local popAt = pivot * CFrame.new(0, 2.1, 2.6)", "pop:FireAllClients(popAt.Position"),
        }.items():
            src = text(MAP / name)
            for needle in needles:
                self.assertIn(needle, src, f"{name} missing {needle}")

    def test_hl_lm_copies_keep_their_map_guards(self) -> None:
        self.assertIn("BETA village build skipped", text(MAP / "VillageCavern.luau"))
        self.assertIn('mapKey.Value ~= "BETA"', text(MAP / "SeamFloor.luau"))
        self.assertIn('mapKey.Value ~= "BETA"', text(MAP / "HoleGrid.luau"))


if __name__ == "__main__":
    unittest.main()
