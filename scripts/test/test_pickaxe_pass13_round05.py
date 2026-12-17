"""Pass 13 round 5: PickaxeCarry.attach retries the render bind on a repeated attach."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round05Test(unittest.TestCase):
    def test_repeated_attach_retries_render_bind(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.attach"):code.index("function PickaxeCarry.detach")]
        same = fn[fn.index("if state and state.tool == tool and state.character == character then"):fn.index("if state then")]
        self.assertIn("ensureBound()", same)
        self.assertLess(same.index("ensureBound()"), same.index("return state"))


if __name__ == "__main__":
    unittest.main()
