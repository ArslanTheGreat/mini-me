"""Pickaxe feel pass 66 round 05: first seam chip lift (TEST ONLY)."""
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


class PickaxeFeelPass66Round05Test(unittest.TestCase):
    def test_round_05_chip_lift(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipLift = 0.06,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipLift = math.clamp(finiteNumber(CONFIG.firstSeamChipLift, 0.06), 0, 0.25)",
            "part.CFrame = CFrame.new(at + Vector3.new(0, chipLift, 0))",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local chipLift = math.clamp(finiteNumber(CONFIG.firstSeamChipLift, 0.06), 0, 0.25)"), fn.index("part.CFrame = CFrame.new(at + Vector3.new(0, chipLift, 0))"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
