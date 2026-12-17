"""Pass 16 round 14: PickaxeClient.pickaxeIn refuses a disabled or hidden pickaxe."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round14Test(unittest.TestCase):
    def test_pickaxe_in_refuses_disabled_or_hidden(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function pickaxeIn(char)"):code.index("local bound =")]
        guard = "if child.Enabled ~= false and (handle.Transparency or 0) < 1 and (handle.LocalTransparencyModifier or 0) < 1 then"
        self.assertIn("if handle and handle:IsA(\"BasePart\") then", fn)
        self.assertIn(guard, fn)
        self.assertIn("return child", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("return child"))


if __name__ == "__main__":
    unittest.main()
