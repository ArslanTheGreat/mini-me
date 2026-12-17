"""Pass 20 round 19: MineLife.swingReach falls back from a non-finite aim before the flat Unit."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round19Test(unittest.TestCase):
    def test_swing_reach_rejects_non_finite_aim(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function swingReach(player: Player, dir: Vector3?)"):code.index("local function pickaxeInHand(player: Player): boolean")]
        guard = "if aim.X ~= aim.X or aim.Y ~= aim.Y or aim.Z ~= aim.Z or math.abs(aim.X) == math.huge or math.abs(aim.Y) == math.huge or math.abs(aim.Z) == math.huge then"
        look = "local look = (root :: BasePart).CFrame.LookVector"
        flat = "aim = Vector3.new(look.X, 0, look.Z)"
        use = "aim = Vector3.new(aim.X, 0, aim.Z)"
        for line in (guard, look, flat):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(use))
        self.assertLess(fn.index(guard), fn.index(look))
        self.assertLess(fn.index(look), fn.index(flat))
        self.assertLess(fn.index(flat), fn.index(use))


if __name__ == "__main__":
    unittest.main()
