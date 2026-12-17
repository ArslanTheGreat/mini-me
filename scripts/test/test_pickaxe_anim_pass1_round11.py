"""Pickaxe feel pass 1 round 11: pooled hit sparks on every valid hit (TEST ONLY)."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())


class Round11Sparks(unittest.TestCase):
    def test_pooled_sparks_burst_out_of_each_hit(self) -> None:
        c = code(CLIENT)
        pool = c[c.index("local function poolIntact()"):c.index("local function ensurePool()")]
        self.assertIn("for _, slot in ipairs(hitPool.sparks) do", pool)
        self.assertIn("if not slot.part or not slot.part.Parent then", pool)
        ensure_start = c.index("local function ensurePool()")
        ensure = c[ensure_start:c.index("\nensurePool()\n", ensure_start)]
        self.assertIn('spark.Name = "HG_HitSpark"', ensure)
        self.assertIn("for _ = 1, CONFIG.sparkCount do", ensure)
        self.assertIn("spark.Material = Enum.Material.Neon", ensure)
        self.assertIn("spark.Anchored = true", ensure)
        self.assertIn("spark.CanCollide = false", ensure)
        self.assertIn("spark.CastShadow = false", ensure)
        self.assertIn("table.insert(made.sparks, { part = spark, token = 0, tween = nil })", ensure)

        end = c.index("local function impactFrameFlash") if "local function impactFrameFlash" in c else c.index("local function shake")
        sp = c[c.index("local function sparks"):end]
        self.assertIn('if not Juice.on("sparks") then', sp)
        self.assertIn("local made = ensurePool()", sp)
        self.assertIn("sparkCount", sp)
        self.assertIn("Enum.EasingStyle.Quad", sp)
        self.assertIn("CONFIG.sparkReach", sp)
        self.assertIn("+ 0.05, function()", sp)
        self.assertIn("if slot.token == token and spark and spark.Parent then", sp)
        self.assertIn("spark.CFrame = PARK", sp)

        on = c[c.index("local function onImpact"):c.index("local function bindTool")]
        slash_call = re.search(r'\bslash\(at, colour\)|runFx\("slash", slash, at, colour\)', on)
        sparks_call = re.search(r'\bsparks\(at, colour\)|runFx\("sparks", sparks, at, colour\)', on)
        self.assertIsNotNone(slash_call)
        self.assertIsNotNone(sparks_call)
        self.assertLess(slash_call.start(), sparks_call.start())
        self.assertNotIn('Instance.new("Attachment")', raw(CLIENT))


if __name__ == "__main__":
    unittest.main()
