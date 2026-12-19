"""Pass 30 round 08: Mining.oddsOneIn refuses non-number tier."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round08Test(unittest.TestCase):
    def test_round_08_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.oddsOneIn(tier: number): number"):code.index("function Mining.nodeKind(kind: string)")]
        guard = 'if type(tier) ~= "number" and type(tier) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local n = tonumber(tier)"))


if __name__ == "__main__":
    unittest.main()
