"""Pickaxe feel pass 56 round 12: trailing slash segments wait a touch longer (TEST ONLY)."""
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


class PickaxeFeelPass56Round12Test(unittest.TestCase):
    def test_round_12_slash_tail_hold(self) -> None:
        j = code(JUICE)
        self.assertIn("slashTailDelay = 0.020,", j)
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local tailHold = math.clamp(finiteNumber(CONFIG.slashTailDelay, 0.020), 0, 0.05)",
            "delay = delay + (1 - t) * tailHold",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("delay = delay * Juice.hitStreakSlashStagger(state.hitHeat)"), sl.index("delay = delay + (1 - t) * tailHold"))
        self.assertLess(sl.index("delay = delay + (1 - t) * tailHold"), sl.index("local function startFade()"))
        self.assertIn("TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)", sl)
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
