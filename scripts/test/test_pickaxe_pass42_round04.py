"""Pass 42 round 4: MineLifeClient.startStrike contact refuses a non-Instance live character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function startStrike(stage: number)'):code.index('local function swingGap(): number')]
        guards = ['local live = player.Character', 'if live ~= nil and typeof(live) ~= "Instance" then', 'live = nil', 'local liveHum = live and live:FindFirstChildOfClass("Humanoid")']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('local live = player.Character', 'if live ~= nil and typeof(live) ~= "Instance" then'), ('if live ~= nil and typeof(live) ~= "Instance" then', 'live = nil'), ('live = nil', 'local liveHum = live and live:FindFirstChildOfClass("Humanoid")')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
