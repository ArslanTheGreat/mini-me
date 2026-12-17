"""Pass 3 round 11: a Stone+ pickaxe power blow shows 2 after the tier swap."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MINING = SRC / "server" / "PhysicalMining.luau"
CLIENT = SRC / "client" / "PickaxeJuiceClient.luau"
JUICE = SRC / "shared" / "PickaxeJuice.luau"


class MapPass3Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.mining_raw = MINING.read_text(encoding="utf-8")
        self.mining = "\n".join(line.split("--", 1)[0] for line in self.mining_raw.splitlines())
        self.client_raw = CLIENT.read_text(encoding="utf-8")
        self.client = "\n".join(line.split("--", 1)[0] for line in self.client_raw.splitlines())
        self.juice = JUICE.read_text(encoding="utf-8")

    def test_server_records_the_points_the_strike_took(self) -> None:
        strike = self.mining[self.mining.index("function PhysicalMining.strike"):self.mining.index("local function ensureStarterRock")]
        for phrase in (
            "local points = 1",
            "if hasPickaxe and pick >= 2 and hits % 3 == 0 then",
            "hits += 1",
            "points = 2",
            "hits = math.min(hits, needed)",
            'seam:SetAttribute("MineStr", hits)',
            'seam:SetAttribute("LastHitPoints", points)',
        ):
            self.assertIn(phrase, strike, phrase)
        self.assertLess(strike.index('seam:SetAttribute("LastHitPoints", points)'),
                        strike.index("fx:FireClient(player, face, tier, tool.trail, false)"))
        self.assertIn("fx:FireClient(player, face, tier, tool.trail, false)", strike)

    def test_client_reads_the_recorded_points_with_the_old_rule_as_fallback(self) -> None:
        impact = self.client[self.client.index("local function onImpact"):self.client.index("local function bindTool")]
        # a8a9efc0 (Pickaxe pass 5 round 17) changed the fallback call from BETA_Pick to the
        # equipped pickaxe tier via pickNow(); the recorded last-hit points path stays the same.
        for phrase in (
            'local hits = seam and seam:GetAttribute("MineStr")',
            'local points = Juice.hitPoints(pickNow(), hits)',
            'local dealt = seam and seam:GetAttribute("LastHitPoints")',
            'if type(dealt) == "number" and dealt > 0 then',
            "points = math.clamp(math.floor(dealt), 1, 2)",
            "floatNumber(at, points, points >= 2)",
        ):
            self.assertIn(phrase, impact, phrase)
        self.assertNotIn("SetAttribute", self.client, "the client never writes the points")
        self.assertIn("function PickaxeJuice.hitPoints(pick, hits)", self.juice)
        self.assertIn("if p >= 2 and h > 0 and h % 3 == 0 then", self.juice)

    def test_four_hit_seam_power_blow_is_two_after_switching_from_wood_to_stone(self) -> None:
        def strike(old_hits: int, needed: int, pick: int, has_pickaxe: bool) -> tuple[int, int]:
            points = 1
            hits = old_hits + 1
            if has_pickaxe and pick >= 2 and hits % 3 == 0:
                hits += 1
                points = 2
            return min(hits, needed), points

        def old_client_rule(pick: int, hits_after: int) -> int:
            return 2 if pick >= 2 and hits_after > 0 and hits_after % 3 == 0 else 1

        # Wood pick: third hit is one point and MineStr is 3.
        self.assertEqual((3, 1), strike(2, 4, 1, True))
        # Stone pick after the upgrade: third hit breaks a 4-hit seam with two points.
        self.assertEqual((4, 2), strike(2, 4, 2, True))
        # The old client read MineStr 4 and showed 1, hiding the critical callout.
        self.assertEqual(1, old_client_rule(2, 4))
        self.assertEqual(2, strike(2, 4, 2, True)[1])
        # Later tiers keep the same recorded value.
        self.assertEqual(2, strike(2, 4, 8, True)[1])
        # Bare hands still take one point and send no juice event.
        self.assertEqual((3, 1), strike(2, 4, 2, False))


if __name__ == "__main__":
    unittest.main()
