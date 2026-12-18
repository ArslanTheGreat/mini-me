"""Pass 52 round 15: Tools.build refuses a malformed shape.handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Tools.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Tools.build(id, tier)"):code.index("function Tools.describe(id, tier)")]
        guard = 'if type(shape.handle) ~= "table" or typeof(shape.handle.size) ~= "Vector3" or type(shape.handle.key) ~= "string" then'
        noparts = 'print(string.format("[Tools] no handle for tool: %s", tostring(id)))'
        destroy = "tool:Destroy()"
        handle = 'local handle = part(tool, "Handle", shape.handle.size,'
        for s in (guard, noparts, destroy, handle):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(noparts))
        self.assertLess(fn.index(noparts), fn.index(destroy))
        self.assertLess(fn.index(destroy), fn.index(handle))


if __name__ == "__main__":
    unittest.main()
