"""Pickaxe feel pass 60 round 10: the weak-spot shine moves after each hit and hides on break (TEST ONLY)."""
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


class PickaxeFeelPass60Round10Test(unittest.TestCase):
    def test_round_10_weak_spot_moves(self) -> None:
        j = code(JUICE)
        self.assertIn("weakSpotMove = 0.42,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local move = math.clamp(finiteNumber(CONFIG.weakSpotMove, 0.42), 0, 1)",
            "local angle = math.rad((count * 137.5) % 360)",
            "local offset = Vector3.new(math.cos(angle) * move, 0.22 + ((count % 3) - 1) * move * 0.35, math.sin(angle) * move)",
            "part.CFrame = CFrame.new(at + offset)",
            "if breakingHit then",
            "seamHits[seam] = nil",
        ):
            self.assertIn(s, fn)
        impact = c[c.index("local function onImpact"):c.index("local function bindTool")]
        self.assertIn('runFx("weak spot", weakSpot, at, colour, seam, breaking == true)', impact)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
