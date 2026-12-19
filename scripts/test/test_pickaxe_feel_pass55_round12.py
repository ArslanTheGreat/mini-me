"""Pickaxe feel pass 55 round 12: hit sound adds a low tail (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass55Round12Test(unittest.TestCase):
    def test_round_12_sound_tail(self) -> None:
        j = code(JUICE)
        for s in (
            "soundTail = true,",
            "soundTailDelay = 0.075,",
            "soundTailVolume = 0.28,",
            "soundTailPitch = 0.78,",
        ):
            self.assertIn(s, j)
        hit = code(CLIENT)
        hit = hit[hit.index("local function hitSound()"):hit.index("local function seamNear(at: Vector3)")]
        for s in (
            'if Juice.on("soundTail") then',
            "local tailDelay = tonumber(CONFIG.soundTailDelay) or 0.075",
            "local tailVolume = tonumber(CONFIG.soundTailVolume) or 0.28",
            "local tailPitch = tonumber(CONFIG.soundTailPitch) or 0.78",
            "tail.Volume = volumeNow * tailVolume * Juice.hitStreakVolume(state.hitHeat)",
            "tail.PlaybackSpeed = soundPitch(Juice.pitch() * tailPitch)",
            "tail:Play()",
        ):
            self.assertIn(s, hit)
        self.assertLess(hit.index("layer:Play()"), hit.index('if Juice.on("soundTail") then'))
        ensure = code(CLIENT)
        ensure = ensure[ensure.index("local function ensureHitSounds(root)"):ensure.index("local function hitSound()")]
        self.assertIn("for i = 1, 3 do", ensure)
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
