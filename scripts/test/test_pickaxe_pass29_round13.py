"""Pass 29 round 13: ToolOwn.sync refuses a non-Instance player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round13Test(unittest.TestCase):
    def test_round_13_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function ToolOwn.sync(player): string"):code.index("function ToolOwn.equipped(player, id)")]
        guard = 'if typeof(player) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local want, order = wantedIds(player)"))
        self.assertIn("no player", fn[fn.index(guard):fn.index("local want, order = wantedIds(player)")])


if __name__ == "__main__":
    unittest.main()
