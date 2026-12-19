"""Pickaxe feel pass 68 round 12: break blow rim glint and ready print (TEST ONLY)."""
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


class PickaxeFeelPass68Round12Test(unittest.TestCase):
    def test_round_12_slash_break_rim(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakRim = 0.03,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakRim = math.clamp(finiteNumber(CONFIG.slashBreakRim, 0.03), 0, 0.15)",
            "rimGlow = math.clamp(rimGlow + breakRim, 0, 0.4)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local rimGlow = math.clamp(finiteNumber(CONFIG.slashRimGlow, 0.14), 0, 0.35)"), slash.index("local breakRim = math.clamp(finiteNumber(CONFIG.slashBreakRim, 0.03), 0, 0.15)"))
        self.assertLess(slash.index("rimGlow = math.clamp(rimGlow + breakRim, 0, 0.4)"), slash.index("arc.Transparency = math.max(0.02, arc.Transparency - rim * rimGlow)"))
        self.assertIn('print("[Juice] feel pass 68 ready:', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
