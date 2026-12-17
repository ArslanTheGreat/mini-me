"""Pass 8 round 20: MineLife.resetVitals clears stale swing timing attributes on respawn."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round20Test(unittest.TestCase):
    def test_reset_vitals_clears_swing_attrs(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        reset = code[code.index("local function resetVitals(player: Player)"):code.index("local function startHealthLoop()")]
        self.assertIn("player:SetAttribute(\"Mine_SwingAt\", nil)", reset)
        self.assertIn("player:SetAttribute(\"Mine_HitWall\", nil)", reset)
        self.assertLess(reset.index("player:SetAttribute(\"HG_LastRefusal\", nil)"), reset.index("player:SetAttribute(\"Mine_SwingAt\", nil)"))


if __name__ == "__main__":
    unittest.main()
