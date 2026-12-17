"""Pass 10 round 8: MineLifeClient.startStrike rejects an infinite camera aim."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round08Test(unittest.TestCase):
    def test_start_strike_rejects_infinite_aim(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        guard = "if aim.X == math.huge or aim.X == -math.huge or aim.Y == math.huge or aim.Y == -math.huge or aim.Z == math.huge or aim.Z == -math.huge then"
        self.assertIn("aim.Magnitude < 0.1 then", start)
        self.assertIn(guard, start)
        self.assertLess(start.index(guard), start.index("PickaxeSwing.faceAim(ch, aim)"))
        self.assertIn("aim = Vector3.new(0, 0, -1)", start[start.index(guard):])


if __name__ == "__main__":
    unittest.main()
