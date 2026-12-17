"""Pass 15 round 9: PickaxeSwing.camShake cancels on non-number or infinite Health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round09Test(unittest.TestCase):
    def test_cam_shake_cancels_invalid_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local camShakeToken = {}"):code.index("local function fireImpact(character, state)")]
        old = 'if camShakeToken[character] ~= token or not live or (type(live.Health) == "number" and not (live.Health > 0)) then'
        guard = 'if type(liveHealth) ~= "number" or liveHealth == math.huge or liveHealth == -math.huge then'
        self.assertIn(old, fn)
        self.assertIn("local liveHealth = live.Health", fn)
        self.assertIn(guard, fn)
        self.assertIn("return", fn[fn.index(guard):fn.index("local k =", fn.index(guard))])
        self.assertLess(fn.index(old), fn.index("local liveHealth = live.Health"))
        self.assertLess(fn.index("local liveHealth = live.Health"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local k = (4 - frame + 1) / 4"))


if __name__ == "__main__":
    unittest.main()
