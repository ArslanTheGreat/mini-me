"""The mining loop's Roblox-provided sound cues stay wired and honestly documented."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "src"
SOUNDS = SRC / "shared" / "SoundAssets.luau"
SFX = SRC / "shared" / "Sfx.luau"
BOOT = SRC / "server" / "Boot.luau"
CLIENT = SRC / "client" / "Main.client.luau"
DOCS = ROOT / "docs" / "free-assets.md"

CUES = {
    "PickaxeSwing": "rbxasset://sounds/swordslash.wav",
    "PickaxeImpact": "rbxasset://sounds/hit.wav",
    "VeinBreak": "rbxasset://sounds/glassbreak.wav",
    "Discovery": "rbxasset://sounds/electronicpingshort.wav",
    "PadPurchase": "rbxasset://sounds/clickfast.wav",
}


class FreeSoundTests(unittest.TestCase):
    def test_the_built_in_paths_are_pinned_once(self) -> None:
        text = SOUNDS.read_text(encoding="utf-8")
        for name, path in CUES.items():
            pattern = rf"{name} = \{{ id = \"{re.escape(path)}\""
            self.assertRegex(text, pattern)
        self.assertIn("cue = function(name: string)", text)
        self.assertNotIn("rbxassetid://", text)
        # Every path belongs to the shared table; no other source file may repeat it.
        for source in (SFX, BOOT, CLIENT):
            for path in CUES.values():
                self.assertNotIn(path, source.read_text(encoding="utf-8"), source.name)

    def test_one_factory_owns_sound_creation(self) -> None:
        text = SFX.read_text(encoding="utf-8")
        self.assertIn("assets.cue(name)", text)
        self.assertIn("create_sound()", text)
        self.assertIn("sound.SoundId = cue.id", text)
        self.assertIn("function Sfx.make", text)
        self.assertIn("function Sfx.make_local", text)
        # The shared module must stay pure for `luau-analyze`; callers inject the table
        # and Roblox globals, so Sfx has no require, script, Instance or Enum of its own.
        self.assertNotIn("require", text)
        self.assertNotIn("script", text)
        self.assertNotIn("Instance.new", text)
        self.assertNotIn("Enum.", text)

    def test_the_server_uses_the_factory_for_positional_cues(self) -> None:
        text = BOOT.read_text(encoding="utf-8")
        self.assertIn("local Sfx = require", text)
        self.assertIn("local function new_sound()", text)
        self.assertIn("Enum.RollOffMode.InverseTapered", text)
        for cue in ("PickaxeSwing", "PickaxeImpact", "VeinBreak"):
            self.assertIn(f'Sfx.make(SoundAssets, core, "{cue}", new_sound, TAPERED)', text)
        self.assertIn('Sfx.make(SoundAssets, pad, "PadPurchase", new_sound, TAPERED)', text)
        self.assertIn("deposit.swing:Play()", text)
        self.assertIn("deposit.impact:Play()", text)
        self.assertIn("deposit.breakSound:Play()", text)
        self.assertIn("purchase:Play()", text)

    def test_the_first_discovery_chime_is_client_local_and_preloaded(self) -> None:
        text = CLIENT.read_text(encoding="utf-8")
        self.assertIn('Sfx.make_local(SoundAssets, audio, "Discovery"', text)
        self.assertIn('Instance.new("Sound")', text)
        self.assertIn('Instance.new("Sound")', text)
        self.assertIn("ContentProvider:PreloadAsync", text)
        self.assertIn("discoverySound:Play()", text)
        self.assertIn("audio.Parent = SoundService", text)

    def test_the_research_is_honest_about_licences_and_low_poly_sources(self) -> None:
        # Prose wraps; assert against the words, not the line breaks.
        text = " ".join(DOCS.read_text(encoding="utf-8").split())
        for phrase in ("Kenney", "CC0", "asset:write", "Roblox-provided", "Quaternius", "Poly Pizza"):
            self.assertIn(phrase, text)
        self.assertIn("75 positional sound instances across four cue types", text)
        self.assertIn("76 Sound instances across five cue types", text)
        self.assertIn("24/24/24/3", text)
        self.assertNotIn("57 positional sound instances across four cue types", text)
        self.assertNotIn("exact per-cue counts (18/18/18/3)", text)
        self.assertNotIn("license-free", text.lower())
        self.assertNotIn("the game is not silent", text.lower())


if __name__ == "__main__":
    unittest.main()
