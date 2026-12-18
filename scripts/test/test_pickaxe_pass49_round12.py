"""Pass 49 round 12: guard against malformed pickaxe state or data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass49Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function soundIdNow(): string"):code.index("local function ensureHitSounds(root)", code.index("local function soundIdNow(): string"))]
        guard = 'if type(CONFIG) ~= "table" then'
        read = 'local id = CONFIG.soundId'
        self.assertIn(guard, fn)
        self.assertIn('return "rbxassetid://6895079853"', fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
