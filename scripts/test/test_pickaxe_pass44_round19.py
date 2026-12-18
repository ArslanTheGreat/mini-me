"""Pass 44 round 19: OreNodes.dress refuses a non-number/non-string Config.seamHits.

New in pass 44: dress stamped Config.seamHits raw onto the Hits attribute before
validCount sanitized it.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round19Test(unittest.TestCase):
    def test_round_19_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function OreNodes.dress(node: any, index: number): string"):code.index("function OreNodes.start(root: any)")]
        read = "local seamHits = Config.seamHits"
        guard = 'if type(seamHits) ~= "number" and type(seamHits) ~= "string" then'
        fallback = "seamHits = 4"
        self.assertIn(read, fn)
        self.assertIn(guard, fn)
        self.assertIn(fallback, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(fallback))


if __name__ == "__main__":
    unittest.main()
