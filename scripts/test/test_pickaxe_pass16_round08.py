"""Pass 16 round 8: PickaxeCarry, PickaxeSwing and MineLifeClient treat Humanoid.SeatPart as seated even when Sit lags."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round08Test(unittest.TestCase):
    def test_seat_part_counts_as_seated(self) -> None:
        root = ROOT / "projects/hidden-gems-beta/src"
        carry = code_only((root / "client" / "PickaxeCarry.luau").read_text(encoding="utf-8"))
        swing = code_only((root / "shared" / "PickaxeSwing.luau").read_text(encoding="utf-8"))
        mine = code_only((root / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        target = carry[carry.index("function PickaxeCarry.targetFor"):carry.index("local state = nil")]
        play = swing[swing.index("function PickaxeSwing.playR6"):swing.index("function PickaxeSwing.play(character")]
        face = swing[swing.index("function PickaxeSwing.faceAim"):swing.index("PickaxeSwing.Players = Players")]
        loop = swing[swing.index("RunService.PreSimulation:Connect"):swing.index("function PickaxeSwing.stop(character)")]
        start = mine[mine.index("local function startStrike(stage: number)"):mine.index("local function swingGap(): number")]
        click = mine[mine.index("local function swing()"):mine.index("local patternConn = nil")]
        cb = start[start.index("swingArm(function()"):]
        self.assertIn("if hum.SeatPart ~= nil then", target)
        self.assertIn("if hum.SeatPart ~= nil then", play)
        self.assertIn("if hum and hum.SeatPart ~= nil then", face)
        self.assertIn("if hum.SeatPart ~= nil then", loop)
        self.assertIn("if hum.SeatPart ~= nil then", start)
        self.assertIn("if hum.SeatPart ~= nil then", click)
        self.assertIn("if liveHum.SeatPart ~= nil then", cb)


if __name__ == "__main__":
    unittest.main()
