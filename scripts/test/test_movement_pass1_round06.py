"""Movement audit pass 1 round 6: Locomotion updates HG_MoveWalkSpeed when speed changes.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOCO = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "Locomotion.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round06Test(unittest.TestCase):
    def test_walk_speed_attribute_refreshes_during_burst(self) -> None:
        code = strip_comments(LOCO.read_text(encoding="utf-8"))
        self.assertIn("local lastWalkSpeed = nil", code)
        report = code[code.index("local function report()"):code.index("local function build")]
        self.assertIn("lastWalkSpeed = walk", report)
        self.assertIn("local walk = tonumber(humanoid.WalkSpeed)", report)
        self.assertIn('player:SetAttribute("HG_MoveWalkSpeed", walk)', report)
        heartbeat = code[code.index("RunService.Heartbeat:Connect"):code.index("Locomotion.state = function")]
        self.assertIn("if humanoid.WalkSpeed ~= lastWalkSpeed then", heartbeat)
        self.assertIn("report()", heartbeat)


if __name__ == "__main__":
    unittest.main()
