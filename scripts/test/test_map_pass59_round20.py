"""Map audit pass 59 round 20 (TEST ONLY)."""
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


class MapPass59Round20(unittest.TestCase):
    def test_fix(self):
        z = ZS.read_text(encoding="utf-8")
        self.assertIn("player.CharacterRemoving", z)
        self.assertIn("player.CharacterAdded", z)
        self.assertIn("respawnHold = false", z)
        party = (ROOT / "projects/hidden-gems/src/client/PartyTrail.luau").read_text(encoding="utf-8")
        setup = party[party.index("local function setup(character: Model)"):party.index("local function on_character(")]
        self.assertLess(setup.index("teardown()"), setup.index("Instance.new(\"Folder\")"))
        self.assertIn("clear_attachments(root)", setup)
        ik = (ROOT / "projects/hidden-gems/src/client/CharacterIK.luau").read_text(encoding="utf-8")
        setup_ik = ik[ik.index("local function setup(character: Model)"):ik.index("function CharacterIK.start()")]
        self.assertIn("clear()", setup_ik)
        self.assertIn("make_control(humanoid", setup_ik)
        make_ik = ik[ik.index("local function make_control("):ik.index("local function setup(character: Model)")]
        self.assertIn("Instance.new(\"IKControl\")", make_ik)
        log = (CAP59 / "respawn-proof.log").read_text(encoding="utf-8")
        self.assertIn("ONE CLEAN SET: 1", log)


if __name__ == "__main__":
    unittest.main()
