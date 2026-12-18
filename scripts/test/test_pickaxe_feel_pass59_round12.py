"""Pickaxe feel pass 59 round 12: the impact frame warms a little more so the flash sinks into the hit colour (TEST ONLY)."""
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


class PickaxeFeelPass59Round12Test(unittest.TestCase):
    def test_round_12_frame_warm(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_59 = 59", j)
        self.assertIn("impactFrameWarm = 0.08,", j)
        c = code(CLIENT)
        frame = c[c.index("local function impactFrameFlash"):c.index("local function shake")]
        for s in (
            "local warm = math.clamp((scale - 1) * 1.6 + finiteNumber(swing and swing.barWarm, 0) + Juice.hitStreakWarm(state.hitHeat), 0, 0.55)",
            "local frameWarm = math.clamp(finiteNumber(CONFIG.impactFrameWarm, 0.08), 0, 0.3)",
            "warm = math.clamp(warm + frameWarm, 0, 0.55)",
        ):
            self.assertIn(s, frame)
        self.assertLess(frame.index("local warm = math.clamp((scale - 1) * 1.6"), frame.index("local frameWarm = math.clamp(finiteNumber(CONFIG.impactFrameWarm, 0.08), 0, 0.3)"))
        self.assertLess(frame.index("local frameWarm = math.clamp(finiteNumber(CONFIG.impactFrameWarm, 0.08), 0, 0.3)"), frame.index("impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228):Lerp(hot, warm)"))
        self.assertIn('feel pass 59 ready: slash rim heat/bend/center width, star core, ring white, spark lift, frame warm', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
