"""Pickaxe feel pass 1 round 10: pooled visible slash arc that lingers about one second (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())


class Round10SlashArc(unittest.TestCase):
    def test_pooled_slash_arc_shows_on_hit_and_lingers(self) -> None:
        r = raw(CLIENT)
        c = code(CLIENT)
        pool = c[c.index("local function poolIntact()"):c.index("local function ensurePool()")]
        self.assertIn("for _, slot in ipairs(hitPool.slash) do", pool)
        self.assertIn("if not part.Parent then", pool)
        ensure_start = c.index("local function ensurePool()")
        ensure = c[ensure_start:c.index("\nensurePool()\n", ensure_start)]
        self.assertIn('arc.Name = "HG_HitArc"', ensure)
        self.assertIn("arc.Material = Enum.Material.Neon", ensure)
        self.assertIn("arc.Anchored = true", ensure)
        self.assertIn("arc.CanCollide = false", ensure)
        self.assertIn("arc.CanQuery = false", ensure)
        self.assertIn("arc.CanTouch = false", ensure)
        self.assertIn("arc.CastShadow = false", ensure)
        self.assertIn("for _ = 1, slashSlots do", ensure)
        self.assertIn("for _ = 1, slashSegments do", ensure)
        self.assertIn("local poolSlashLength = math.max(0.05, finiteNumber(CONFIG.slashLength, 0.74))", ensure)
        self.assertIn("Vector3.new(poolSlashLength, poolSlashThickness, poolSlashDepth)", ensure)

        slash = c[c.index("local function slash"):c.index("local function impactFrameFlash") if "local function impactFrameFlash" in c else c.index("local function shake")]
        self.assertIn('if not Juice.on("slash") then', slash)
        self.assertIn("state.nextSlash = state.nextSlash % #made.slash + 1", slash)
        self.assertIn("arc.Transparency = 0.08", slash)
        self.assertIn("slashSeconds", slash)
        self.assertIn("Enum.EasingStyle.Quad", slash)
        self.assertIn("Transparency = 1", slash)
        self.assertIn("+ 0.05, function()", slash)
        self.assertIn("if slot.token == token then", slash)
        self.assertIn("arc.CFrame = PARK", slash)
        on = c[c.index("local function onImpact"):c.index("local function bindTool")]
        self.assertIn("flash(at, colour)", on)
        self.assertRegex(on, r'\bslash\(at, colour\)|runFx\("slash", slash, at, colour\)')
        # Locked no-trail/no-aura and client-only rules stay true.
        for gone in ("HG_Slash", "Instance.new(\"Trail\")", "Instance.new(\"Attachment\")", "Instance.new(\"PointLight\")",
                     "SetAttribute", "PickaxeSwing"):
            self.assertNotIn(gone, r, gone)
        self.assertIn('Instance.new("Part")', r)


if __name__ == "__main__":
    unittest.main()
