"""Pass 12 round 11: PickaxeCarry.resolve rejects a non-finite rest fallback."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round11Test(unittest.TestCase):
    def test_resolve_rejects_nonfinite_rest_fallback(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function resolve(st)"):code.index("function PickaxeCarry.step")]
        self.assertIn("local raw = joint.C0", fn)
        self.assertIn("st.restC0 = if finiteCFrame(raw) then raw else nil", fn)
        self.assertIn("if not finiteCFrame(st.restC0) then", fn)
        self.assertLess(fn.index("if not finiteCFrame(st.restC0) then"), fn.rindex("return joint"))
        self.assertIn("return nil", fn)


if __name__ == "__main__":
    unittest.main()
