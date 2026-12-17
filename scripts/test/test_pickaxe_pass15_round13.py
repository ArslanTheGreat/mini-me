"""Pass 15 round 13: PickaxeSwing.attach does not anchor a sprint-wind-posed shoulder."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round13Test(unittest.TestCase):
    def test_attach_skips_sprint_wind_anchor(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.attach(tool, character)"):code.index("function PickaxeSwing.detach(_tool, character)")]
        guard = "if joint and anchors[character] == nil and type(runArms) == \"number\" and runArms == runArms and math.abs(runArms) ~= math.huge and runArms > 0.002 then"
        self.assertIn('character:GetAttribute("HG_RunArmsWeight")', fn)
        self.assertIn(guard, fn)
        self.assertIn("return nil", fn[fn.index(guard):])
        self.assertLess(fn.index("if (handle.Transparency or 0) >= 1 or (handle.LocalTransparencyModifier or 0) >= 1 then"), fn.index("local runArms"))
        self.assertLess(fn.index(guard), fn.index("anchors[character] = joint.C0"))
        self.assertIn("if joint and anchors[character] == nil then", fn[fn.index(guard):])


if __name__ == "__main__":
    unittest.main()
