"""Pickaxe feel pass 58 round 12: the breaking blow adds a short low knock under the trailing tick (TEST ONLY)."""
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


class PickaxeFeelPass58Round12Test(unittest.TestCase):
    def test_round_12_break_sound_layer(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_58 = 58", j)
        for s in (
            "soundBreak = true,",
            "soundBreakDelay = 0.115,",
            "soundBreakVolume = 0.22,",
            "soundBreakPitch = 0.62,",
        ):
            self.assertIn(s, j)
        c = code(CLIENT)
        hit = c[c.index("local function hitSound()"):c.index("local function seamNear(at: Vector3)")]
        for s in (
            'if state.impactBreakHit == true and Juice.on("soundBreak") then',
            "local breakDelay = tonumber(CONFIG.soundBreakDelay) or 0.115",
            "local breakVolume = tonumber(CONFIG.soundBreakVolume) or 0.22",
            "local breakPitch = tonumber(CONFIG.soundBreakPitch) or 0.62",
            "knock.Volume = volumeNow * breakVolume * Juice.hitStreakVolume(state.hitHeat)",
            "knock.PlaybackSpeed = soundPitch(Juice.pitch() * breakPitch)",
        ):
            self.assertIn(s, hit)
        impact = c[c.index("local function onImpact"):c.index("local function bindTool")]
        self.assertIn("state.impactBreakHit = breaking == true", impact)
        self.assertIn("state.impactBreakHit = false", impact)
        self.assertLess(impact.index("state.impactBreakHit = breaking == true"), impact.index("hitSound()"))
        self.assertLess(impact.index("hitSound()"), impact.rindex("state.impactBreakHit = false"))
        state_src = c[c.index("local state = {"):c.index("local function clearLook")]
        self.assertIn("impactBreakHit = false,", state_src)
        clear = c[c.index("local function clearLook"):c.index("local function pickNow")]
        self.assertIn("state.impactBreakHit = false", clear)
        self.assertIn('feel pass 58 ready: slash core heat/tail lift/tail taper, star tilt, dust drift, chip spin, break sound', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
