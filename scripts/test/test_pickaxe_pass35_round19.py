"""Pass 35 round 19: PhysicalMining.spawnCore refuses a non-number Config.coreSeconds before tonumber.

New in pass 35: pass 24 round 11 guarded a non-finite or out-of-range core life after tonumber; the raw table or boolean Config value was still passed to tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round19Test(unittest.TestCase):
    def test_round_19_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function spawnCore"):code.index("function PhysicalMining.looseCore")]
        guard = 'if type(Config.coreSeconds) ~= "number" and type(Config.coreSeconds) ~= "string" then'
        reset = "Config.coreSeconds = nil"
        read = "local coreSeconds = tonumber(Config.coreSeconds) or 60"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
