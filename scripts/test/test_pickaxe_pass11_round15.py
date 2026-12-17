"""Pass 11 round 15: PickaxeJuiceClient.onImpact rejects a non-finite Impact point."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round15Test(unittest.TestCase):
    def test_impact_rejects_non_finite_point(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onImpact(at, _tier, hitColour, breaking)"):code.index("local function bindTool(tool)")]
        self.assertIn("if typeof(at) ~= \"Vector3\" then", fn)
        self.assertIn("if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z", fn)
        self.assertIn("at.X == math.huge", fn)
        self.assertLess(fn.index("if typeof(at) ~= \"Vector3\" then"), fn.index("if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z"))
        self.assertLess(fn.index("if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z"), fn.index("local character = state.character"))


if __name__ == "__main__":
    unittest.main()
