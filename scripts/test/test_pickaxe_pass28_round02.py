"""Pass 28 round 2: Mining.nodeKind refuses a non-string kind."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.nodeKind(kind: string)"):code.index("function Mining.makeCore(")]
        guard = 'if type(kind) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local def = Config.nodes[kind]"))
        block = fn[fn.index(guard):fn.index("local def = Config.nodes[kind]")]
        self.assertIn("assert(false", block)


if __name__ == "__main__":
    unittest.main()
