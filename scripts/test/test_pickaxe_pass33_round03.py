"""Pass 33 round 3: PickaxeJuiceClient.ensureHitSounds stops and destroys old pooled sounds on rebuild.

New in pass 33: pass 3 round 9 rebuilt the pool when a sound lost its parent but left the old Sound instances parented to the root."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round03Test(unittest.TestCase):
    def test_round_03_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensureHitSounds(root)"):code.index("local function hitSound()")]
        stale = fn[fn.index("if stale then"):fn.index("local hitSoundRoot = root") if "local hitSoundRoot = root" in fn else fn.index("hitSoundRoot = root")]
        self.assertIn("for _, sound in ipairs(hitSounds) do", stale)
        self.assertIn("sound:Destroy()", stale)
        self.assertLess(stale.index("sound:Destroy()"), fn.index("hitSoundRoot = root"))


if __name__ == "__main__":
    unittest.main()
