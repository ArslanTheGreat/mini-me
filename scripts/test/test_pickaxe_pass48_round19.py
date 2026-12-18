"""Pass 48 round 19: ToolOwn.sync refuses a non-Instance Tools.build result."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function ToolOwn.sync(player): string"):code.index("function ToolOwn.equipped(player, id)")]
        guard = 'if fresh ~= nil and typeof(fresh) ~= "Instance" then'
        build = "local fresh = Tools.build(id, tier)"
        read = "if fresh then"
        self.assertIn(guard, fn)
        self.assertIn("fresh = nil", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(build), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
