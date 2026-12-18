"""Pass 32 round 20: PhysicalMining.spawnCore refuses a non-number coreCutSeconds before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function spawnCore"):code.index("local function seededRoll")]
        guard = 'if type(Config.coreCutSeconds) ~= "number" and type(Config.coreCutSeconds) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("Config.coreCutSeconds = nil", fn)
        read = "local coreCutSeconds = tonumber(Config.coreCutSeconds) or 2.0"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
