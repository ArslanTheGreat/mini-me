"""Pass 48 round 17: PickaxeJuiceClient.onImpact refuses a non-Instance state.tool."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onImpact(at, _tier, hitColour, breaking)"):code.index("local function bindTool(tool)")]
        guard = 'if state.tool ~= nil and typeof(state.tool) ~= "Instance" then'
        read = "if state.tool.Parent ~= character then"
        self.assertIn(guard, fn)
        self.assertIn("return", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
