"""Pass 18 round 9: MineLife.swingGap rejects an infinite tool Cooldown and infinite config gap."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round09Test(unittest.TestCase):
    def test_server_swing_gap_rejects_infinite_gap(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        gap = code[code.index("local function swingGap(player: Player): number"):code.index("local swingWired = nil")]
        tool_guard = "if cooldown and cooldown > 0 and cooldown ~= math.huge and cooldown ~= -math.huge then"
        cfg_guard = "if fallback and fallback > 0 and fallback == fallback and fallback ~= math.huge and fallback ~= -math.huge then"
        self.assertIn(tool_guard, gap)
        self.assertIn(cfg_guard, gap)
        self.assertLess(gap.index(tool_guard), gap.index("return cooldown"))
        self.assertLess(gap.index(cfg_guard), gap.index("return fallback"))
        self.assertLess(gap.index("return fallback"), gap.index("return PickaxeLadder.GAP_BASE"))


if __name__ == "__main__":
    unittest.main()
