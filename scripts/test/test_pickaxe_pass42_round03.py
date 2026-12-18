"""Pass 42 round 3: MineLifeClient.publishPattern refuses a non-Instance player.Character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function publishPattern(stage: number, phase: string, buffered: boolean)'):code.index('print("[Swing] pattern: "')]
        guards = ['local ch = player.Character', 'if ch ~= nil and typeof(ch) ~= "Instance" then', 'ch = nil', 'if ch then']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('local ch = player.Character', 'if ch ~= nil and typeof(ch) ~= "Instance" then'), ('if ch ~= nil and typeof(ch) ~= "Instance" then', 'ch = nil'), ('ch = nil', 'if ch then')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
