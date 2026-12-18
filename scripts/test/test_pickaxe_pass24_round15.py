"""Pass 24 round 15: Mining.oddsOneIn falls back on a non-finite or fractional tier."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round15Test(unittest.TestCase):
    def test_odds_one_in_guards_tier(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.oddsOneIn(tier: number): number"):code.index("function Mining.nodeKind(kind: string)")]
        read = "local n = tonumber(tier)"
        guard = "if not n or n ~= n or math.abs(n) == math.huge then"
        w = "local w = Config.tierWeights[math.clamp(math.floor(n), 1, #Config.tierWeights)]"
        zero = "if w <= 0 then return math.huge end"
        for line in (read, guard, "n = 1", w, zero):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertIn("n = 1", fn[fn.index(guard):fn.index(w)])
        self.assertLess(fn.index(guard), fn.index(w))
        self.assertLess(fn.index(w), fn.index(zero))
        self.assertNotIn("math.clamp(tier, 1", fn)


if __name__ == "__main__":
    unittest.main()
