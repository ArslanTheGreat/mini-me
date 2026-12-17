"""Pass 17 round 10: MineLifeClient.swing bare-hand refusal clears the click cooldown."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round10Test(unittest.TestCase):
    def test_bare_hand_refusal_clears_cooldown(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        click = code[code.index("local function swing()"):code.index("local patternConn = nil")]
        guard = "if not toolOnCharacter() then"
        self.assertIn(guard, click)
        block = click[click.index(guard):click.index("local now = os.clock()")]
        self.assertIn("nextSwingAt = 0", block)
        self.assertLess(block.index('publishPattern(0, "idle", false)'), block.index("nextSwingAt = 0"))
        self.assertLess(block.index("nextSwingAt = 0"), block.index("return"))


if __name__ == "__main__":
    unittest.main()
