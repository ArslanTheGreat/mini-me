"""Pass 36 round 10: PhysicalMining.spawnCore coreSeconds refuses a non-number value"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round10Test(unittest.TestCase):
    def test_round_10_core_seconds(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function spawnCore"):code.index("local CORE_ROLL_SEED")]
        guard = 'if type(Config.coreSeconds) ~= "number" and type(Config.coreSeconds) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn('Config["coreSeconds"] = nil', fn)
        self.assertLess(fn.index(guard), fn.index("local coreSeconds = tonumber(Config.coreSeconds) or 60"))


if __name__ == "__main__":
    unittest.main()
