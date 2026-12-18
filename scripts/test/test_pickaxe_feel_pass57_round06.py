"""Pickaxe feel pass 57 round 06: the leading slash tip flares thicker as well as longer (TEST ONLY)."""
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


class PickaxeFeelPass57Round06Test(unittest.TestCase):
    def test_round_06_slash_tip_flare(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_57 = 57", j)
        self.assertIn("slashTipFlare = 0.12,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function impactStar")]
        for s in (
            "local tipFlare = math.clamp(finiteNumber(CONFIG.slashTipFlare, 0.12), 0, 0.4)",
            "arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 + lead * tipFlare), arc.Size.Z)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local tipGrow = math.clamp(finiteNumber(CONFIG.slashTipGrow, 0.16), 0, 0.4)"), slash.index("local tipFlare"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
