"""Pass 7 round 20: MineLife.resetVitals clears the stale refusal attribute on respawn."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round20Test(unittest.TestCase):
    def test_reset_vitals_clears_refusal(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        reset = code[code.index("local function resetVitals(player: Player)"):code.index("local function startHealthLoop()")]
        self.assertIn('player:SetAttribute("HG_LastRefusal", nil)', reset)
        self.assertIn("swingAt[player] = nil", reset)
        self.assertLess(reset.index("swingAt[player] = nil"), reset.index('player:SetAttribute("HG_LastRefusal", nil)'))


if __name__ == "__main__":
    unittest.main()
