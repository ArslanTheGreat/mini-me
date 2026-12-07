"""The mining loop's license-free sound cues stay wired to the server and client."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOUNDS = ROOT / "projects" / "hidden-gems" / "src" / "shared" / "SoundAssets.luau"
BOOT = ROOT / "projects" / "hidden-gems" / "src" / "server" / "Boot.luau"
CLIENT = ROOT / "projects" / "hidden-gems" / "src" / "client" / "Main.client.luau"
DOCS = ROOT / "docs" / "free-assets.md"

CUES = {
    "PickaxeSwing": "rbxasset://sounds/swordslash.wav",
    "PickaxeImpact": "rbxasset://sounds/hit.wav",
    "VeinBreak": "rbxasset://sounds/glassbreak.wav",
    "Discovery": "rbxasset://sounds/electronicpingshort.wav",
    "PadPurchase": "rbxasset://sounds/clickfast.wav",
}


class FreeSoundTests(unittest.TestCase):
    def test_the_built_in_paths_are_pinned(self) -> None:
        text = SOUNDS.read_text(encoding="utf-8")
        for name, path in CUES.items():
            self.assertIn(f"{name} = \"{path}\"", text)
        self.assertIn("table.freeze", text)
        self.assertNotIn("rbxassetid://", text)

    def test_the_server_owns_positional_swing_impact_and_break(self) -> None:
        text = BOOT.read_text(encoding="utf-8")
        self.assertIn("local SoundAssets = require", text)
        self.assertIn("local function make_sound", text)
        self.assertIn("sound.RollOffMode = Enum.RollOffMode.InverseTapered", text)
        self.assertIn("SoundAssets.PickaxeSwing", text)
        self.assertIn("SoundAssets.PickaxeImpact", text)
        self.assertIn("SoundAssets.VeinBreak", text)
        self.assertIn("SoundAssets.PadPurchase", text)
        self.assertIn("deposit.swing:Play()", text)
        self.assertIn("deposit.impact:Play()", text)
        self.assertIn("deposit.breakSound:Play()", text)
        self.assertIn("purchase:Play()", text)

    def test_the_first_discovery_chime_is_client_local(self) -> None:
        text = CLIENT.read_text(encoding="utf-8")
        self.assertIn("local SoundAssets = require", text)
        self.assertIn("SoundAssets.Discovery", text)
        self.assertIn("discoverySound:Play()", text)
        self.assertIn("audio.Parent = SoundService", text)

    def test_the_research_and_upload_limits_are_documented(self) -> None:
        text = DOCS.read_text(encoding="utf-8")
        for phrase in ("Kenney", "CC0", "asset:write", "10 audio uploads"):
            self.assertIn(phrase, text)
        self.assertIn("built-in", text.lower())


if __name__ == "__main__":
    unittest.main()
