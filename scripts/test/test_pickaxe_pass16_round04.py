"""Pass 16 round 4: PickaxeSwing.attach re-anchors when the shoulder joint is replaced."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round04Test(unittest.TestCase):
    def test_attach_reanchors_replaced_joint(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        self.assertIn("local anchorJoints = {}", code)
        fn = code[code.index("function PickaxeSwing.attach(tool, character)"):code.index("function PickaxeSwing.detach(_tool, character)")]
        det = code[code.index("function PickaxeSwing.detach(_tool, character)"):code.index("local function measure(character, state, label: string)")]
        stale = "if joint and anchors[character] ~= nil and anchorJoints[character] ~= joint then"
        self.assertIn(stale, fn)
        self.assertIn("anchorJoints[character] = nil", fn[fn.index(stale):])
        self.assertIn("anchorJoints[character] = joint", fn)
        self.assertIn("anchorJoints[character] = nil", det)
        self.assertLess(fn.index("local runArms"), fn.index(stale))
        self.assertLess(fn.index(stale), fn.index("if joint and anchors[character] == nil then"))


if __name__ == "__main__":
    unittest.main()
