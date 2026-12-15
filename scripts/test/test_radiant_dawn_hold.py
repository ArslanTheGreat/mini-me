"""Item 10 Radiant - Dawn Hold: contract, server window, next-cut grade, one caught fall and client ring."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
ULTIMATE = SRC / "shared" / "Ultimate.luau"
SERVER = SRC / "server" / "GirlUltimate.luau"
CUTTING = SRC / "server" / "CuttingHouse.luau"
MINING = SRC / "server" / "PhysicalMining.luau"
LANDING = SRC / "shared" / "Landing.luau"
RING = SRC / "client" / "RadiantRing.luau"
BAR = SRC / "client" / "UltimateBar.luau"


def source(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class RadiantContractTest(unittest.TestCase):
    def test_contract_has_the_radiant_numbers(self) -> None:
        ultimate = source(ULTIMATE)
        radiant = re.search(r"Radiant = \{(.*?)\n\t\}", ultimate, re.S)
        self.assertIsNotNone(radiant)
        row = radiant.group(1)
        for text in ("wired = true", 'name = "Dawn Hold"', 'kind = "dawn"',
                     "seams = 0", "radius = 0", "duration = 8.0", "seconds = 8.0",
                     "grade = 1", "catches = 1", "catch = 1"):
            self.assertIn(text, row, text)
        self.assertIn("Ultimate.COOLDOWN = 45", ultimate)
        self.assertIn("Ultimate.WIRED_FAMILIES = 6", ultimate)
        self.assertIn("Ultimate.TOTAL_FAMILIES = 6", ultimate)


class RadiantServerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.server = source(SERVER)
        self.cutting = source(CUTTING)
        self.mining = source(MINING)
        self.landing = source(LANDING)

    def test_server_sets_an_eight_second_window_with_one_cut_and_one_catch(self) -> None:
        for text in (
            'if row.kind == "dawn" or row.kind == "radiant" then',
            "local duration = row.duration or row.seconds or 8.0",
            "local bonus = row.grade or 1",
            "local catches = row.catches or row.catch or 1",
            'player:SetAttribute("HG_DawnUntil", untilAt)',
            'player:SetAttribute("HG_DawnCutReady", true)',
            'player:SetAttribute("HG_DawnFallReady", true)',
            'player:SetAttribute("HG_DawnGrade", bonus)',
            'player:SetAttribute("HG_DawnCatches", catches)',
            'player:SetAttribute("HG_DawnRing", true)',
            "warm ring %.1f s, next core cut +%d grade, next fall caught %d",
        ):
            self.assertIn(text, self.server, text)
        self.assertIn("Ultimate.canFire(s.charge, os.clock(), s.readyAt, family)", self.server)
        self.assertIn("s.charge = 0", self.server)
        self.assertIn("s.readyAt = os.clock() + Ultimate.COOLDOWN", self.server)

    def test_next_core_cut_pays_one_grade_higher_once(self) -> None:
        for text in (
            "function CuttingHouse.gradeNameFor(core, gradeBonus)",
            "local letters = Config.gradeNames or { \"I\", \"II\", \"III\", \"IV\", \"V\" }",
            "return letters[math.min(at + step, #letters)] or tostring(name)",
            "function CuttingHouse.rateFor(core, gradeBonus)",
            "local shards = row[CuttingHouse.gradeNameFor(core, gradeBonus)]",
            "local cutBonus = 0",
            'player:GetAttribute("HG_DawnUntil")',
            'player:GetAttribute("HG_DawnCutReady") == true',
            "local shards, glimmer = CuttingHouse.rateFor(core, cutBonus)",
            'player:SetAttribute("HG_DawnCutReady", false)',
        ):
            self.assertIn(text, self.cutting, text)
        for text in (
            'player:GetAttribute("HG_DawnUntil")',
            'player:GetAttribute("HG_DawnCutReady") == true',
            "shards, glimmer = CuttingHouse.rateFor(row, gradeBonus)",
            "local paidGrade = if type(CuttingHouse.gradeNameFor) == \"function\" then CuttingHouse.gradeNameFor(row, gradeBonus) else tostring(row.gradeName)",
            'player:SetAttribute("HG_DawnCutReady", false)',
            'player:SetAttribute("HG_DawnCutUsed", now)',
        ):
            self.assertIn(text, self.mining, text)
        # The cut is consumed only after the wallet accepts the payment.
        paid_at = self.mining.index('player:SetAttribute("HG_DawnCutReady", false)')
        wallet_at = self.mining.index("local paid, balance = Wallet.add(player, \"shards\"")
        self.assertGreater(paid_at, wallet_at, "the grade bonus must not be spent on a refused cut")

    def test_next_fall_is_caught_once_with_no_damage(self) -> None:
        for text in (
            'local dawnUntil = tonumber(player:GetAttribute("HG_DawnUntil")) or 0',
            "if now < dawnUntil and player:GetAttribute(\"HG_DawnFallReady\") == true then",
            "caught = true",
            "damage = 0",
            'player:SetAttribute("HG_DawnFallReady", false)',
            'player:SetAttribute("HG_DawnFallUsed", now)',
            "return { tier = tier, effect = effect, damage = damage, caught = caught }",
        ):
            self.assertIn(text, self.landing, text)
        # The health write is guarded by damage > 0, so a caught fall leaves health alone.
        catch_at = self.landing.index("caught = true")
        health_at = self.landing.index("humanoid.Health = math.max(0, before - damage)")
        self.assertLess(catch_at, health_at)


class RadiantClientTest(unittest.TestCase):
    def setUp(self) -> None:
        self.ring = source(RING)
        self.ring_code = strip_comments(self.ring)
        self.bar = source(BAR)

    def test_ring_is_light_only_and_makes_nothing_until_play(self) -> None:
        for text in (
            'Rings.FOLDER = "HG_RadiantRing"',
            "Rings.MAX_PARTS = 10",
            "Rings.RINGS = 2",
            "Rings.RAYS = 8",
            "Rings.DURATION = 8.0",
            "Rings.FADE = 0.5",
            "Rings.WARM = Color3.fromRGB(255, 214, 120)",
            "Rings.WARM_HOT = Color3.fromRGB(255, 236, 180)",
            "Rings.LIGHT_RANGE = 16",
            "Rings.LIGHT_BRIGHTNESS = 1.2",
            "Enum.Material.Neon",
            "p.Anchored = true",
            "p.CanCollide = false",
            "light.Range = Rings.LIGHT_RANGE",
            "light.Brightness = Rings.LIGHT_BRIGHTNESS",
            "light.Color = Rings.WARM_HOT",
            "for index = 1, Rings.RAYS do",
        ):
            self.assertIn(text, self.ring, text)
        for bad in ("ScreenGui", "BlurEffect", "ColorCorrection", "Camera", "Shake", "Sound",
                    "UserInputService", "Highlight"):
            self.assertNotIn(bad, self.ring, bad)
        self.assertNotIn('Instance.new("Part")', self.ring.split("local function stop", 1)[0],
                         "nothing is made at module load")

    def test_ring_cleans_up_on_death_respawn_and_eight_seconds(self) -> None:
        for text in (
            "humanoid.Died:Connect(finish)",
            "player.CharacterRemoving:Connect(finish)",
            "task.delay(Rings.DURATION, finish)",
            "if active ~= state then",
            "state.folder:Destroy()",
        ):
            self.assertIn(text, self.ring, text)
        self.assertIn("if not root or not humanoid or humanoid.Health <= 0 then", self.ring)

    def test_bar_uses_the_existing_control_and_calls_ring_on_fire(self) -> None:
        self.assertIn('require(script.Parent:WaitForChild("RadiantRing"))', self.bar)
        self.assertIn('elseif payload.family == "Radiant" then', self.bar)
        self.assertIn("RadiantRing.play(payload)", self.bar)
        self.assertIn("press.Activated:Connect(fire)", self.bar)
        self.assertIn("Enum.KeyCode.V", self.bar)
        self.assertNotIn("HG_RadiantFire", self.bar)


if __name__ == "__main__":
    unittest.main()
