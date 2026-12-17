"""Pass 16 round 3: PickaxeSwing.detach ignores a stale unequip from another tool."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round03Test(unittest.TestCase):
    def test_detach_respects_tool_identity(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(character, kind, onImpact)")]
        fn = code[code.index("function PickaxeSwing.detach(_tool, character)"):code.index("local function measure(character, state, label: string)")]
        guard = "if _tool and live and live.tool and live.tool ~= _tool then"
        self.assertIn("tool = tool,", play)
        self.assertIn("local live = active[character]", fn)
        self.assertIn(guard, fn)
        self.assertIn("return true", fn[fn.index(guard):fn.index("PickaxeSwing.release(character)", fn.index(guard))])
        self.assertLess(fn.index(guard), fn.index("PickaxeSwing.release(character)"))


if __name__ == "__main__":
    unittest.main()
