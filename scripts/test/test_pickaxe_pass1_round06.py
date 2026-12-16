"""Pass 1 round 6: client click respects equipped pickaxe Cooldown before next swing."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round06Test(unittest.TestCase):
    def test_swing_reads_tool_cooldown_before_pattern_tap(self) -> None:
        code = strip_comments(CLIENT.read_text(encoding="utf-8"))
        self.assertIn("local nextSwingAt = 0", code)
        self.assertIn("local function swingGap(): number", code)
        self.assertIn('local fromTool = tool and tool:GetAttribute("Cooldown")', code)
        self.assertIn("return PickaxeTiers.HIT_INTERVAL or 0.66", code)
        swing = code[code.index("local function swing()"):code.index("local patternConn = nil")]
        self.assertIn("local now = os.clock()", swing)
        self.assertIn("if now < nextSwingAt then", swing)
        self.assertIn("nextSwingAt = now + swingGap()", swing)
        self.assertLess(swing.index("if now < nextSwingAt then"), swing.index("PickaxeClip.patternTap(pattern)"))
        self.assertLess(swing.index("nextSwingAt = now + swingGap()"), swing.index("startStrike(stage)"))
        added = code[code.index("player.CharacterAdded:Connect(function(char)"):]
        self.assertIn("nextSwingAt = 0", added)


if __name__ == "__main__":
    unittest.main()
