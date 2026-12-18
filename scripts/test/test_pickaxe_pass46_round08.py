"""Pass 46 round 8: PickaxeJuiceClient.ensureHitSounds refuses a non-Instance root."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensureHitSounds(root)"):code.index("local function hitSound()")]
        guard = 'if root ~= nil and typeof(root) ~= "Instance" then'
        read = "local stale = hitSoundRoot ~= root or #hitSounds == 0"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return {}", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
