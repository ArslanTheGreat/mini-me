"""Pass 15 round 14: MineLifeClient.startStrike rejects an aim whose magnitude overflows."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round14Test(unittest.TestCase):
    def test_start_strike_rejects_overflowed_aim_magnitude(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        inf = "if aim.X == math.huge or aim.X == -math.huge or aim.Y == math.huge or aim.Y == -math.huge or aim.Z == math.huge or aim.Z == -math.huge then"
        self.assertIn("local aimMag = aim.Magnitude", start)
        guard = "if not (aimMag >= 0.1) or aimMag == math.huge or aimMag ~= aimMag then"
        self.assertIn(guard, start)
        self.assertIn("aim = Vector3.new(0, 0, -1)", start[start.index(guard):])
        self.assertLess(start.index(inf), start.index("local aimMag = aim.Magnitude"))
        self.assertLess(start.index(guard), start.index("PickaxeSwing.faceAim(ch, aim)"))


if __name__ == "__main__":
    unittest.main()
