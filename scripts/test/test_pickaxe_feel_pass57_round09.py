"""Pickaxe feel pass 57 round 09: a short branch forks off the fresh crack glint (TEST ONLY)."""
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


class PickaxeFeelPass57Round09Test(unittest.TestCase):
    def test_round_09_crack_branch(self) -> None:
        j = code(JUICE)
        self.assertIn("impactCrackBranch = true,", j)
        self.assertIn("impactCrackBranchScale = 0.55,", j)
        c = code(CLIENT)
        pool = c[c.index("local crackSlot"):c.index("local state = {")]
        self.assertIn("for _ = 1, 3 do", pool)
        crack = c[c.index("local function impactCrack"):c.index("local function impactRing")]
        for s in (
            "local branchScale = math.clamp(finiteNumber(CONFIG.impactCrackBranchScale, 0.55), 0.2, 1)",
            'if i == 3 and Juice.on("impactCrackBranch") then',
            "local branchLength = length * branchScale",
            "bar.CFrame = basis * CFrame.new(length * 0.04, 0, -0.02) * CFrame.Angles(0, 0, math.rad(62 + roll))",
        ):
            self.assertIn(s, crack)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
