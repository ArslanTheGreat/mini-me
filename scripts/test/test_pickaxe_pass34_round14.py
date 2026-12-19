"""Pass 34 round 14: PickaxeJuiceClient.pickNow refuses a non-Instance character"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round14Test(unittest.TestCase):
    def test_round_14_pick_now_character(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function pickNow(): number"):code.index("local function profileNow()")]
        guard = 'if typeof(character) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertIn("character = nil", fn)
        self.assertLess(fn.index("local character = player.Character"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("character:GetChildren()"))


if __name__ == "__main__":
    unittest.main()
