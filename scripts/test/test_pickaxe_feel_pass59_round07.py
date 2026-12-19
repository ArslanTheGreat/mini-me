"""Pickaxe feel pass 59 round 07: the slash bows upward through its centre as it lingers (TEST ONLY)."""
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


class PickaxeFeelPass59Round07Test(unittest.TestCase):
    def test_round_07_slash_bend(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_59 = 59", j)
        self.assertIn("slashBend = 0.04,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "arc.CFrame = arc.CFrame + Vector3.new(0, (1 - t) * tailLift, 0)",
            "local slashBend = math.clamp(finiteNumber(CONFIG.slashBend, 0.04), 0, 0.15)",
            "local bendBand = 1 - math.abs(t - 0.5) * 2",
            "arc.CFrame = arc.CFrame + Vector3.new(0, bendBand * slashBend, 0)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.CFrame = arc.CFrame + Vector3.new(0, (1 - t) * tailLift, 0)"), slash.index("local slashBend = math.clamp(finiteNumber(CONFIG.slashBend, 0.04), 0, 0.15)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
