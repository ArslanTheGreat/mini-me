"""Map audit pass 59 round 07 (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP58 = ROOT / "captures/map-audit-pass58"
CAP59 = ROOT / "captures/map-audit-pass59"


class MapPass59Round07(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        fn = s[s.index("local function listener_folder("):s.index("local function make_listener_router(")]
        self.assertIn('player:FindFirstChild("PlayerGui")', fn)
        self.assertIn('child.Name == WILDLIFE_AUDIO_FOLDER', fn)
        self.assertIn('Instance.new("Folder")', fn)
        build = s[s.index("local function build_one("):s.index("local function nearest_player(")]
        self.assertIn("make_listener_router(species, cue, pitch, cue_range(species))", build)
        self.assertNotIn("Sfx.make(SoundAssets, body, species.cue", build)


if __name__ == "__main__":
    unittest.main()
