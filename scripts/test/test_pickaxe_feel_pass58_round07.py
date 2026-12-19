"""Pickaxe feel pass 58 round 07: the trailing slash edge lifts slightly as it lingers (TEST ONLY)."""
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


class PickaxeFeelPass58Round07Test(unittest.TestCase):
    def test_round_07_slash_trail_lift(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_58 = 58", j)
        self.assertIn("slashTailLift = 0.07,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "arc.CFrame = basis * CFrame.new(radial.X * radius, radial.Y * radius, -0.08)",
            "local tailLift = math.clamp(finiteNumber(CONFIG.slashTailLift, 0.07), 0, 0.25)",
            "arc.CFrame = arc.CFrame + Vector3.new(0, (1 - t) * tailLift, 0)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.CFrame = basis * CFrame.new(radial.X * radius, radial.Y * radius, -0.08)"), slash.index("local tailLift = math.clamp(finiteNumber(CONFIG.slashTailLift, 0.07), 0, 0.25)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
