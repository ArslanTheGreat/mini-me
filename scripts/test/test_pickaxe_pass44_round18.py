"""Pass 44 round 18: MiningService.reward refuses a non-string Kind attribute.

New in pass 44: reward passed any truthy Kind attribute straight to Mining.makeCore.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function reward(player, model, quiet)"):code.index("local function setSpent(model, spent)")]
        read = "local kind = model:GetAttribute('Kind')"
        guard = "if type(kind) ~= 'string' or kind == '' then"
        fallback = "kind = 'tier1'"
        self.assertIn(read, fn)
        self.assertIn(guard, fn)
        self.assertIn(fallback, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(fallback))


if __name__ == "__main__":
    unittest.main()
