"""Map audit pass 59 round 19 (TEST ONLY)."""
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


class MapPass59Round19(unittest.TestCase):
    def test_fix(self):
        s = ZS.read_text(encoding="utf-8")
        fn = s[s.index("local function ensure_bed(name: string): Sound?"):s.index("local function set_mix(level: number)")]
        self.assertIn('local want = "CinderBed_" .. name', fn)
        self.assertIn("if keep == nil then keep = child else child:Destroy() end", fn)
        self.assertIn("if keep then", fn)
        p = CAP59 / "respawn-proof.log"
        self.assertTrue(p.is_file(), str(p))
        log = p.read_text(encoding="utf-8")
        self.assertIn("PASS59 RESPAWN PROOF OK", log)
        self.assertIn("spawn one clean bed, no duplicate effects or beds", log)
        self.assertIn("duplicateBeds=0", log)
        self.assertIn("streetPlaying=1", log)


if __name__ == "__main__":
    unittest.main()
