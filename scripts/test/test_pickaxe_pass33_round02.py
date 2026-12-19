"""Pass 33 round 2: PickaxeJuiceClient.stopHitSounds destroys pooled Sound instances.

New in pass 33: pass 3 round 4 stopped the pooled ticks and dropped the table but left both Sound instances parented to the old root."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("stopHitSounds = function()"):code.index("local function ensureHitSounds(root)")]
        self.assertIn("sound:Stop()", fn)
        self.assertIn("sound:Destroy()", fn)
        self.assertLess(fn.index("sound:Stop()"), fn.index("sound:Destroy()"))


if __name__ == "__main__":
    unittest.main()
