"""Pass 35 round 18: PhysicalMining.spawnCore refuses a non-number Config.revealSeconds before tonumber.

New in pass 35: pass 24 round 11 guarded a non-finite or out-of-range reveal time after tonumber; the raw table or boolean Config value was still passed to tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function spawnCore"):code.index("function PhysicalMining.looseCore")]
        guard = 'if type(Config.revealSeconds) ~= "number" and type(Config.revealSeconds) ~= "string" then'
        reset = "Config.revealSeconds = nil"
        read = "local glowSeconds = tonumber(Config.revealSeconds) or 6"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
