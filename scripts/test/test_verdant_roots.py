"""Item 10 Verdant - Root Answer: contract, server roots, critter hold/slow and client effect."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
ULTIMATE = SRC / "shared" / "Ultimate.luau"
SERVER = SRC / "server" / "GirlUltimate.luau"
MINE = SRC / "server" / "MineLife.luau"
BAR = SRC / "client" / "UltimateBar.luau"
ROOTS = SRC / "client" / "VerdantRoots.luau"


def source(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class VerdantContractTest(unittest.TestCase):
    def test_contract_has_the_verdant_numbers(self) -> None:
        ultimate = source(ULTIMATE)
        for text in (
            "wired = true",
            'name = "Root Answer"',
            'kind = "roots"',
            "radius = 18",
            "targets = 3",
            "hold = 3.0",
            "damage = 15",
            "ticks = 3",
            "slow = 0.4",
            "slowSeconds = 2.0",
            "duration = 5.0",
            "Ultimate.WIRED_FAMILIES = 6",
            "Ultimate.COOLDOWN = 45",
        ):
            self.assertIn(text, ultimate, text)

    def test_all_families_are_wired_now(self) -> None:
        ultimate = source(ULTIMATE)
        self.assertIn("Ultimate.WIRED_FAMILIES = 6", ultimate)
        for name in ("Ember", "Tide", "Umbra", "Verdant", "Gale", "Radiant"):
            block = re.search(rf"{name} = \{{(.*?)\n\t\}}", ultimate, re.S)
            self.assertIsNotNone(block, name)
            self.assertIn("wired = true", block.group(1), name)


class VerdantServerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.server = source(SERVER)
        self.mine = source(MINE)

    def test_roots_filter_three_nearest_live_critters_and_exclude_worms(self) -> None:
        self.assertIn("ROOT_KINDS = { beetle = true, moth = true, crab = true, bat = true }", self.server)
        self.assertNotIn("worm = true", self.server)
        self.assertIn('thing:GetAttribute("Kind")', self.server)
        self.assertIn('thing:GetAttribute("HP")', self.server)
        self.assertIn("if flat <= radius and math.abs(at.Y - position.Y) <= vertical then", self.server)
        self.assertIn("row.targets or 3", self.server)
        self.assertIn("math.sqrt(dx * dx + dz * dz)", self.server)

    def test_roots_set_three_second_hold_five_second_slow_and_three_ticks(self) -> None:
        for text in (
            'model:SetAttribute("HG_RootUntil", rootUntil)',
            'model:SetAttribute("HG_RootSlowUntil", slowUntil)',
            "local rootUntil = now + hold",
            "local slowUntil = now + duration",
            "MineLife.playerHit(player, model, 15)",
            "for step = 1, (row.ticks or 3) - 1 do",
            "task.delay(step * 1.0, tick)",
            "payload.roots = roots or {}",
            'if row.kind == "roots" then',
        ):
            self.assertIn(text, self.server, text)
        self.assertIn("15 * (row.ticks or 3)", self.server)

    def test_cooldown_and_full_bar_gate_still_owns_the_fire(self) -> None:
        self.assertIn("Ultimate.canFire(s.charge, os.clock(), s.readyAt, family)", self.server)
        self.assertIn("s.charge = 0", self.server)
        self.assertIn("s.readyAt = os.clock() + Ultimate.COOLDOWN", self.server)

    def test_critter_loop_holds_then_slows_to_sixty_percent(self) -> None:
        loop_start = self.mine.index("local function loopCritter")
        loop_end = self.mine.index("local function tierPoints", loop_start)
        loop = self.mine[loop_start:loop_end]
        self.assertIn('tonumber(creature.model:GetAttribute("HG_RootUntil"))', loop)
        self.assertIn('tonumber(creature.model:GetAttribute("HG_RootSlowUntil"))', loop)
        self.assertIn("if now < rootUntil then", loop)
        self.assertIn("speed * 0.6", loop)
        # Pickaxe pass 39 round 3 (c65f24d4) added a raw read and type guard before tonumber.
        self.assertEqual(2, loop.count("creature.model:GetAttribute(\"HG_RootUntil\")"),
                         "root attribute is read once raw and once through the guard per tick")
        self.assertIn("rooted targets stay held in place", self.mine)
        self.assertIn("if os.clock() >= rootedUntil then", self.mine, "rooted targets are not shoved by a hit")

    def test_bats_skip_rooted_targets(self) -> None:
        bite_start = self.mine.index("local function startBatBites")
        bite_end = self.mine.index("function MineLife.start", bite_start)
        bites = self.mine[bite_start:bite_end]
        # Pickaxe pass 38 round 17 (8bd2b497) reads the raw attribute before a type guard and tonumber.
        self.assertIn('local rawRootUntil = c.model:GetAttribute("HG_RootUntil")', bites)
        self.assertIn("local rootUntil = tonumber(rawRootUntil) or 0", bites)
        self.assertIn("now >= rootUntil", bites)
        self.assertIn('c.kind == "bat"', bites)


class VerdantClientTest(unittest.TestCase):
    def setUp(self) -> None:
        self.roots = source(ROOTS)
        self.bar = source(BAR)

    def test_bar_uses_the_existing_control_and_calls_roots_when_verdant_fires(self) -> None:
        self.assertIn('require(script.Parent:WaitForChild("VerdantRoots"))', self.bar)
        self.assertIn('if payload.family == "Verdant" then', self.bar)
        self.assertIn("Roots.play(payload)", self.bar)
        self.assertIn("press.Activated:Connect(fire)", self.bar)
        self.assertIn("Enum.KeyCode.V", self.bar)
        self.assertNotIn("HG_VerdantFire", self.bar)
        self.assertNotIn("TextButton", self.roots)

    def test_effect_has_fixed_max_parts_and_no_screen_or_camera_effect(self) -> None:
        for text in (
            'Roots.FOLDER = "HG_VerdantRoots"',
            "Roots.MAX_PARTS = 20",
            "Roots.TARGETS = 3",
            "Roots.SPOKES = 8",
            "Roots.BANDS = 3",
            "Roots.HOLD = 3.0",
            "Roots.DURATION = 5.0",
            "Roots.FADE = 0.4",
            "Vector3.new(0.4, 0.4, 3)",
            "Anchored = true",
            "CanCollide = false",
            'light.Range = 12',
            "light.Brightness = 1.0",
            "light.Color = Roots.GREEN",
            "Color3.fromRGB(96, 124, 78)",
            "for bandIndex = 1, Roots.BANDS do",
            "for index = 1, Roots.SPOKES do",
            "TweenInfo.new(0.25",
        ):
            self.assertIn(text, self.roots, text)
        for bad in ("ScreenGui", "BlurEffect", "ColorCorrection", "Camera", "Shake", "Sound", "UserInputService"):
            self.assertNotIn(bad, self.roots, bad)
        self.assertNotIn("Instance.new(\"Part\")", self.roots.split("local function stop", 1)[0],
                         "nothing is made at module load")

    def test_effect_cleans_up_on_death_respawn_and_five_seconds(self) -> None:
        for text in (
            "humanoid.Died:Connect(finish)",
            "player.CharacterRemoving:Connect(finish)",
            "task.delay(Roots.DURATION, finish)",
            "if active ~= state then",
            "state.folder:Destroy()",
        ):
            self.assertIn(text, self.roots, text)
        self.assertIn("if #targets == 0 then", self.roots)
        self.assertIn("for index = 1, math.min(#raw, Roots.TARGETS) do", self.roots)


if __name__ == "__main__":
    unittest.main()
