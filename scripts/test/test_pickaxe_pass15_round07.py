"""Pass 15 round 7: PickaxeSwing.playR6 refuses a detached character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round07Test(unittest.TestCase):
    def test_play_refuses_detached_character(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.playR6"):code.index("local tool = toolOf(character)")]
        guard = "if not character.Parent then"
        self.assertIn(guard, fn)
        self.assertIn("return 0", fn[fn.index(guard):])
        self.assertIn("[Swing] detached character: no swing", fn)
        self.assertLess(fn.index("if not character then"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index('print("[Swing] detached character: no swing")'))


if __name__ == "__main__":
    unittest.main()
