"""Pickaxe feel pass 55 round 06: slash arc rim glints (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass55Round06Test(unittest.TestCase):
    def test_round_06_slash_rim_glow(self) -> None:
        self.assertIn("slashRimGlow = 0.14,", code(JUICE))
        sl = code(CLIENT)
        sl = sl[sl.index("local function slash(at: Vector3, colour: Color3)"):sl.index("local function sparks(at: Vector3, colour: Color3)")]
        for s in (
            "local rimGlow = math.clamp(finiteNumber(CONFIG.slashRimGlow, 0.14), 0, 0.35)",
            "local rim = math.abs(t - 0.5) * 2",
            "arc.Transparency = math.max(0.02, arc.Transparency - rim * rimGlow)",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("arc.Transparency = math.max(0.02, arc.Transparency - lead * leadGlow)"), sl.index("local rimGlow = math.clamp(finiteNumber(CONFIG.slashRimGlow, 0.14), 0, 0.35)"))
        self.assertLess(sl.index("arc.Transparency = math.max(0.02, arc.Transparency - rim * rimGlow)"), sl.index("local delay = order * stagger"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
