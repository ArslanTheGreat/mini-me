"""Pickaxe feel pass 54 round 06: slash arc gains a bright core band (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass54Round06Test(unittest.TestCase):
    def test_round_06_slash_core_band(self) -> None:
        self.assertIn("slashCoreGlow = 0.22,", code(JUICE))
        sl = code(CLIENT)
        sl = sl[sl.index("local function slash(at: Vector3, colour: Color3)"):sl.index("local function sparks(at: Vector3, colour: Color3)")]
        for s in (
            "local coreGlow = math.clamp(finiteNumber(CONFIG.slashCoreGlow, 0.22), 0, 0.5)",
            "local coreBand = 1 - math.abs(t - 0.5) * 2",
            "arc.Transparency = math.max(0.02, arc.Transparency - coreGlow * coreBand)",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("arc.Transparency = math.min(1, arc.Transparency + (tailAlpha - arc.Transparency) * (1 - t))"), sl.index("local coreGlow = math.clamp(finiteNumber(CONFIG.slashCoreGlow, 0.22), 0, 0.5)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
