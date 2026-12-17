"""Pass 4 round 13: MineLifeClient contact callback refuses to send after death or a character swap."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round13Test(unittest.TestCase):
    def test_contact_callback_live_guard(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        cb = start[start.index("swingArm(function()"):]
        self.assertIn("local live = player.Character", cb)
        self.assertIn('local liveHum = live and live:FindFirstChildOfClass("Humanoid")', cb)
        self.assertIn('if live ~= ch or not liveHum or (type(liveHum.Health) == "number" and liveHum.Health <= 0) then', cb)
        self.assertIn("return", cb)
        self.assertLess(cb.index("if live ~= ch"), cb.index("sent = true"))
        self.assertLess(cb.index("sent = true"), cb.index("ev:FireServer(aim)"))


if __name__ == "__main__":
    unittest.main()
