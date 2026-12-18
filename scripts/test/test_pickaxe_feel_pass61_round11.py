"""Pickaxe feel pass 61 round 11: break dust uses breakDustLift and resets pooled puffs after fading (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass61Round11Test(unittest.TestCase):
    def test_round_11_break_dust_lift_and_reset(self) -> None:
        j = code(JUICE)
        self.assertIn("breakDustLift = 0.10,", j)
        c = code(CLIENT)
        fn = c[c.index("local function breakDust"):c.index("local function breakShade")]
        for s in (
            'if type(CONFIG.breakDustLift) ~= "number" and type(CONFIG.breakDustLift) ~= "string" then',
            "local lift = math.clamp(finiteNumber(CONFIG.breakDustLift, 0.10), 0, 0.4)",
            "puff.CFrame = puff.CFrame + Vector3.new(0, lift, 0)",
            "local token = slot.token",
            "if slot.token == token and puff.Parent then",
            "puff.CFrame = PARK",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("puff.CFrame = CFrame.new(at + dir * 0.12)"), fn.index("puff.CFrame = puff.CFrame + Vector3.new(0, lift, 0)"))
        self.assertLess(fn.index("slot.tween:Play()"), fn.index("if slot.token == token and puff.Parent then"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
