"""Pickaxe feel pass 63 round 06: ore impact frame reads warm (TEST ONLY)."""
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


class PickaxeFeelPass63Round06Test(unittest.TestCase):
    def test_round_06_ore_impact_frame_warm(self) -> None:
        j = code(JUICE)
        self.assertIn("oreImpactFrameWarm = 0.06,", j)
        c = code(CLIENT)
        frame = c[c.index("local function impactFrameFlash"):c.index("local function shake")]
        for s in (
            "local oreFlashWarm = if state.impactOreHit == true then math.clamp(finiteNumber(CONFIG.oreImpactFrameWarm, 0.06), 0, 0.25) else 0",
            "impactFrame.BackgroundColor3 = impactFrame.BackgroundColor3:Lerp(Color3.fromRGB(255, 214, 120), oreFlashWarm)",
        ):
            self.assertIn(s, frame)
        self.assertLess(frame.index("impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228):Lerp(hot, warm)"), frame.index("local oreFlashWarm = if state.impactOreHit == true then math.clamp(finiteNumber(CONFIG.oreImpactFrameWarm, 0.06), 0, 0.25) else 0"))
        self.assertLess(frame.index("impactFrame.BackgroundColor3 = impactFrame.BackgroundColor3:Lerp(Color3.fromRGB(255, 214, 120), oreFlashWarm)"), frame.index('if Juice.on("impactBar") then'))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
