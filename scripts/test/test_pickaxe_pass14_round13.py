"""Pass 14 round 13: PickaxeSwing.attach rejects a non-finite shoulder C0 anchor."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round13Test(unittest.TestCase):
    def test_swing_attach_requires_finite_anchor(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        self.assertIn("local function finiteCFrame(cf): boolean", code)
        self.assertIn("if not ok then", code[code.index("local function finiteCFrame(cf): boolean"):code.index("local function handOf(character)")])
        fn = code[code.index("function PickaxeSwing.attach(tool, character)"):code.index("function PickaxeSwing.detach(_tool, character)")]
        guard = "if joint and (not finiteCFrame(joint.C0) or not finiteCFrame(anchors[character])) then"
        self.assertIn(guard, fn)
        self.assertIn("anchors[character] = nil", fn[fn.index(guard):])
        self.assertIn("return nil", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("return joint"))


if __name__ == "__main__":
    unittest.main()
