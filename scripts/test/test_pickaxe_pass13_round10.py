"""Pass 13 round 10: PickaxeClient.pickaxeIn requires a BasePart Handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round10Test(unittest.TestCase):
    def test_pickaxe_in_requires_basepart_handle(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function pickaxeIn(char)"):code.index("local bound =")]
        self.assertIn('local handle = child:FindFirstChild("Handle")', fn)
        self.assertIn('if handle and handle:IsA("BasePart") then', fn)
        self.assertIn("return child", fn)
        self.assertLess(fn.index('local handle = child:FindFirstChild("Handle")'), fn.index("return child"))


if __name__ == "__main__":
    unittest.main()
