"""Pass 3 round 17: server creature swing gap fallback uses the ladder tier gap."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round17Test(unittest.TestCase):
    def test_server_swing_gap_fallback_uses_ladder(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        gap = code[code.index("local function swingGap(player: Player): number"):code.index("local swingWired = nil")]
        self.assertNotIn("return 0.35", gap)
        self.assertIn("Config.economy and Config.economy.toolSwingGap", gap)
        self.assertIn('player:GetAttribute("BETA_Pick")', gap)
        self.assertIn("math.clamp(math.floor(", gap)
        self.assertIn("return PickaxeLadder.GAP_BASE", gap)
        self.assertIn("local PickaxeLadder = require(", code)


if __name__ == "__main__":
    unittest.main()
