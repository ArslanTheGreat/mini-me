"""Pass 51 round 11: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        start = code.index("function Mining.nodeKind(kind: string)")
        end = code.index("function Mining.makeCore(")
        fn = code[start:end]
        read = "local def = Config.nodes[kind]"
        guard = 'if type(def) ~= "table" then'
        old = "assert(def, 'unknown node kind ' .. tostring(kind))"
        for s in (read, guard, old):
            self.assertIn(s, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(old))
        self.assertIn("assert(false", fn[fn.index(guard):fn.index(old)])


if __name__ == "__main__":
    unittest.main()
