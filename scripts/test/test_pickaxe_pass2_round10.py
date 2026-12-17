"""Pass 2 round 10: MineLife creature swing throttle uses the equipped pickaxe Cooldown."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ML = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass2Round10Test(unittest.TestCase):
    def test_swing_throttle_uses_tool_cooldown(self) -> None:
        code = strip_comments(ML.read_text(encoding="utf-8"))
        self.assertIn("local function swingGap(player: Player): number", code)
        gap = code[code.index("local function swingGap(player: Player): number"):code.index("local swingWired = nil")]
        self.assertIn('GetAttribute("Cooldown")', gap)
        self.assertIn("return cooldown", gap)
        self.assertIn("return PickaxeLadder.GAP_BASE", gap)
        self.assertIn("if now - (swingAt[player] or -1) < swingGap(player) then return end", code)
        self.assertNotIn("< 0.35 then return end", code)


if __name__ == "__main__":
    unittest.main()
