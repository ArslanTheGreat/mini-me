"""Pickaxe feel pass 54 round 12: hit sound layers a short higher tick (TEST ONLY)."""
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


class PickaxeFeelPass54Round12Test(unittest.TestCase):
    def test_round_12_sound_layer(self) -> None:
        j = code(JUICE)
        for s in (
            "soundLayer = true,",
            "soundLayerDelay = 0.035,",
            "soundLayerVolume = 0.55,",
            "soundLayerPitch = 1.35,",
        ):
            self.assertIn(s, j)
        c = code(CLIENT)
        hit = c[c.index("local function hitSound()"):c.index("local function seamNear(at: Vector3)")]
        for s in (
            'if Juice.on("soundLayer") then',
            "local layerDelay = tonumber(CONFIG.soundLayerDelay) or 0.035",
            "local layerVolume = tonumber(CONFIG.soundLayerVolume) or 0.55",
            "local layerPitch = tonumber(CONFIG.soundLayerPitch) or 1.35",
            "layer.Volume = volumeNow * layerVolume * Juice.hitStreakVolume(state.hitHeat)",
            "layer.PlaybackSpeed = soundPitch(Juice.pitch() * layerPitch)",
            "layer:Stop()",
            "layer.TimePosition = 0",
            "layer:Play()",
        ):
            self.assertIn(s, hit)
        self.assertLess(hit.index("sound:Play()"), hit.index('if Juice.on("soundLayer") then'))
        self.assertLess(hit.index('if Juice.on("soundLayer") then'), hit.index("layer:Play()"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
