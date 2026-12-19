"""Pass 32 round 18: PhysicalMining.payLooseCore refuses a non-number HG_DawnUntil before tonumber."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass32Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function payLooseCore(player: Player, row)"):code.index("local function spawnCore")]
        self.assertIn('local rawDawnUntil = player:GetAttribute("HG_DawnUntil")', fn)
        guard = 'if type(rawDawnUntil) ~= "number" and type(rawDawnUntil) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("rawDawnUntil = nil", fn)
        read = "if (tonumber(rawDawnUntil) or 0) > now"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
