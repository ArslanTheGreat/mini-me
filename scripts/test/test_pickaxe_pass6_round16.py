"""Pass 6 round 16: PickaxeJuiceClient.onImpact ignores a late Impact with no pickaxe bound."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round16Test(unittest.TestCase):
    def test_juice_impact_requires_tool(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onImpact(at, _tier, hitColour, breaking)"):code.index("local now = os.clock()")]
        self.assertIn("if not state.tool then", fn)
        self.assertIn("return", fn)


if __name__ == "__main__":
    unittest.main()
