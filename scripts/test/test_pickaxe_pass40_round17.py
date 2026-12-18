"""Pass 40 round 17: PickaxeJuiceClient.hitSound refuses a non-Instance state character.

New in pass 40: pass 34 round 20 guarded onImpact's state.character; hitSound still called FindFirstChild on a non-Instance state.character.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round17Test(unittest.TestCase):
    def test_round_17_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function hitSound()'):code.index('local function seamNear(at: Vector3)')]
        self.assertIn('local character = state.character', fn)
        self.assertIn('if character ~= nil and typeof(character) ~= "Instance" then', fn)
        self.assertIn('character = nil', fn)
        self.assertIn('local root = character and character:FindFirstChild("HumanoidRootPart")', fn)
        self.assertLess(fn.index('local character = state.character'), fn.index('if character ~= nil and typeof(character) ~= "Instance" then'))
        self.assertLess(fn.index('if character ~= nil and typeof(character) ~= "Instance" then'), fn.index('character = nil'))
        self.assertLess(fn.index('character = nil'), fn.index('local root = character and character:FindFirstChild("HumanoidRootPart")'))


if __name__ == "__main__":
    unittest.main()
