"""Pass 48 round 08: Mining.nodeKind refuses malformed Config.nodes."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.nodeKind(kind: string)"):code.index("function Mining.makeCore(")]
        guard = 'if type(Config.nodes) ~= "table" then'
        read = "local def = Config.nodes[kind]"
        self.assertIn(guard, fn)
        block = fn[fn.index(guard):fn.index(read)]
        self.assertIn("assert(false", block)
        self.assertIn("unknown node kind", block)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
