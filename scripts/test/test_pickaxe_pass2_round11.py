"""Pass 2 round 11: MineLife creature swing reach respects the aim direction."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ML = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass2Round11Test(unittest.TestCase):
    def test_swing_reach_checks_forward_arc(self) -> None:
        code = strip_comments(ML.read_text(encoding="utf-8"))
        fn = code[code.index("local function swingReach(player: Player"):code.index("local function pickaxeInHand(player: Player): boolean")]
        self.assertIn("dir: Vector3?", fn)
        self.assertIn("local aim = dir", fn)
        self.assertIn("if not aim or aim.Magnitude < 0.1 then", fn)
        self.assertIn("aim = (root :: BasePart).CFrame.LookVector", fn)
        self.assertIn(".Unit", fn)
        self.assertIn("flat.Unit:Dot(aim) >= 0.1", fn)
        self.assertNotIn("_ = dir", code)
        self.assertIn("local hits = swingReach(player, dir)", code)


if __name__ == "__main__":
    unittest.main()
