"""Pass 9 round 2: a HUD panel opened after the tap cancels the contact blow."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round02Test(unittest.TestCase):
    def test_edge_menu_guard_on_contact(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        cb = start[start.index("swingArm(function()"):]
        self.assertIn("if edgeMenuOpen() then", cb)
        self.assertLess(cb.index("if edgeMenuOpen() then"), cb.index("sent = true"))
        self.assertLess(cb.index("sent = true"), cb.index("ev:FireServer(aim)"))


if __name__ == "__main__":
    unittest.main()
