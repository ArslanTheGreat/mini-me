"""Pickaxe feel pass 57 round 07: each slash tilts a few degrees from the clock so repeats do not look stamped (TEST ONLY)."""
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


class PickaxeFeelPass57Round07Test(unittest.TestCase):
    def test_round_07_slash_tilt_jitter(self) -> None:
        j = code(JUICE)
        self.assertIn("slashTiltJitter = 5,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function impactStar")]
        for s in (
            "local tiltJitter = math.clamp(finiteNumber(CONFIG.slashTiltJitter, 5), 0, 15)",
            "tiltDeg = tiltDeg + math.sin((os.clock() * 47) % 360) * tiltJitter",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("tiltDeg = tiltDeg * Juice.hitStreakTilt(state.hitHeat)"), slash.index("local tiltJitter"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
